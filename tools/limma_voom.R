#!/usr/bin/env Rscript
# limma-voom differential expression for RAW counts.
# Called by tools/limma_voom_tools.py via Rscript — inmoose (the pure-Python limma/edgeR
# port used elsewhere) does NOT implement voom, so we use R's canonical limma::voom here.
#
# Python does all sample alignment / group filtering and hands us:
#   counts_csv : genes (rows) x samples (cols), integer, already subset to the 2 contrast groups
#   groups_csv : row.names = sample id, one column 'group' with the group label
# Args: counts_csv groups_csv control treatment out_csv [normalization]
#   normalization : edgeR::calcNormFactors method — TMM (default), TMMwsp, RLE,
#                   upperquartile, or none (raw library sizes; for reproducing papers that
#                   ran voom without normalisation factors).
# Output CSV is DESeq2-compatible: baseMean, log2FoldChange, stat, pvalue, padj, B (rownames = gene).
# Side output <out_csv>.norm.csv: sample, lib.size, norm.factors, effective.lib.size.
#
# The standard limma-voom recipe is DGEList -> calcNormFactors (TMM) -> voom. Without the
# normalisation factors, samples with very different composition / depth get mis-scaled
# log-CPM values and the moderated t-tests lose power (p-values pile near 1).

suppressMessages(library(limma))

args <- commandArgs(trailingOnly = TRUE)
if (length(args) < 5) stop("usage: limma_voom.R counts_csv groups_csv control treatment out_csv [normalization]")
counts_csv <- args[1]; groups_csv <- args[2]
control <- args[3]; treatment <- args[4]; out_csv <- args[5]
norm_method <- if (length(args) >= 6 && nzchar(args[6])) args[6] else "TMM"
allowed <- c("TMM", "TMMwsp", "RLE", "upperquartile", "none")
if (!norm_method %in% allowed) stop(sprintf("unknown normalization '%s'; use one of %s",
                                            norm_method, paste(allowed, collapse = ", ")))

counts <- as.matrix(read.csv(counts_csv, row.names = 1, check.names = FALSE))
grp_df <- read.csv(groups_csv, row.names = 1, check.names = FALSE)

# Align group labels to the counts column order; control as the reference level so
# coef 2 (= the treatment term) is treatment-vs-control, matching DESeq2/edgeR sign.
g <- factor(grp_df[colnames(counts), 1], levels = c(control, treatment))
if (any(is.na(g))) stop("some counts columns have no group label after alignment")

design <- model.matrix(~ g)
lib_size <- colSums(counts)
if (norm_method == "none" && !requireNamespace("edgeR", quietly = TRUE)) {
  # Identical to a DGEList with norm.factors = 1: voom uses colSums as library sizes.
  nf <- rep(1, ncol(counts))
  v <- voom(counts, design, lib.size = lib_size)
} else {
  if (!requireNamespace("edgeR", quietly = TRUE))
    stop("edgeR is required for normalization='", norm_method, "' (install Bioconductor edgeR, ",
         "or pass normalization='none' to reproduce an un-normalised voom run)")
  y <- edgeR::DGEList(counts = counts, group = g)
  y <- edgeR::calcNormFactors(y, method = norm_method)
  nf <- y$samples$norm.factors
  v <- voom(y, design)
}
fit <- eBayes(lmFit(v, design))
tt <- topTable(fit, coef = 2, number = Inf, sort.by = "P")

out <- data.frame(
  baseMean = tt$AveExpr,            # log2-CPM average expression (voom's AveExpr)
  log2FoldChange = tt$logFC,
  stat = tt$t,
  pvalue = tt$P.Value,
  padj = tt$adj.P.Val,
  B = tt$B,
  row.names = rownames(tt),
  check.names = FALSE
)
write.csv(out, out_csv)
write.csv(data.frame(sample = colnames(counts), lib.size = lib_size, norm.factors = nf,
                     effective.lib.size = lib_size * nf),
          paste0(out_csv, ".norm.csv"), row.names = FALSE)
cat("OK", nrow(out), "genes; normalization =", norm_method, "\n")
