# Surrogate variables exactly as the authors' script computes them
# (github.com/MesudeBicak/AlzheimersDiseaseResearch, BCI838vsExerciseAPPPS1Mice/deseq-sva-deg-analysis.R,
#  lines 25-45; cited at paper S2.15.p1):
#   size factors on the full raw matrix; normalized counts filtered to rowSums > 0 and <= 3 zeros;
#   svaseq(norm.cts, mod = model.matrix(~ group), mod0 = model.matrix(~ 1)), n.sv auto-estimated.
# Writes the GEO metadata with SV1..SVk appended (keyed by GSM) for the DE step.
# Usage: Rscript prep_sva_authors.R <raw counts> <GEO metadata csv> <out metadata csv> <out report>
args <- commandArgs(trailingOnly = TRUE)
suppressMessages({library(DESeq2); library(sva)})
data <- read.delim(args[1], check.names = FALSE)
rownames(data) <- as.character(data$GeneID)
data <- as.matrix(data[, -1])
meta <- read.csv(args[2], row.names = 1, check.names = FALSE)
key <- sub("^.*,", "", meta$description)
grp_map <- c("Control" = "BNN", "Administered with BCI-838" = "BNY", "Exposed to physical exercise" = "BYN",
             "Presented with both BCI-838 and physcial exercise" = "BYY")
geo_grp <- ifelse(meta[["characteristics_ch1.1.genotype"]] == "WT", "WT", grp_map[meta[["characteristics_ch1.2.treatment"]]])
names(geo_grp) <- key
# the authors' labels are by column order (script line 25); check they agree with GEO
authors <- c(rep("WT", 5), rep("BNN", 5), rep("BNY", 4), rep("BYN", 5), rep("BYY", 5))
stopifnot(all(geo_grp[colnames(data)] == authors))
coldata <- data.frame(samples = colnames(data), group = factor(authors), row.names = colnames(data))
dds <- DESeqDataSetFromMatrix(data, coldata, ~ group)
dds <- estimateSizeFactors(dds)
norm.cts <- counts(dds, normalized = TRUE)
norm.cts <- norm.cts[rowSums(norm.cts) > 0, ]
norm.cts <- norm.cts[which(rowSums(norm.cts == 0) <= 3), ]
mm <- model.matrix(~ group, colData(dds))
mm0 <- model.matrix(~ 1, colData(dds))
# (a) n.sv = 5 as the paper reports (S2.12.p1) -> SV1..SV5
# (b) n.sv auto-estimated as the script does (num.sv; permutation-based, seed 1) -> ASV1..ASVk
fit5 <- svaseq(norm.cts, mod = mm, mod0 = mm0, n.sv = 5)
set.seed(1)
fit <- svaseq(norm.cts, mod = mm, mod0 = mm0)
out <- meta
for (pair in list(list(fit5, "SV"), list(fit, "ASV"))) {
  sv <- as.matrix(pair[[1]]$sv)
  colnames(sv) <- paste0(pair[[2]], seq_len(ncol(sv)))
  rownames(sv) <- colnames(data)
  for (j in colnames(sv)) out[[j]] <- sv[key, j]
}
write.csv(out, args[3])
writeLines(c(paste("genes_for_svaseq", nrow(norm.cts)), paste("n.sv_auto", fit$n.sv), "n.sv_paper 5",
             paste("sva", as.character(packageVersion("sva"))), paste("DESeq2", as.character(packageVersion("DESeq2")))),
           args[4])
