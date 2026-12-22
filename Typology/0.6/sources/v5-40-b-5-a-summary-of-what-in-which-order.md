# 40 · B.5 · A summary of what, in which order?

Consider the following constructed dataset. Each row represents one run and each column one observation time. All values are in the same units.

| Run | Time 1 | Time 2 | Time 3 | Peak |
| --- | --- | --- | --- | --- |
| First | 9 | 2 | 1 | 9 |
| Second | 1 | 9 | 2 | 9 |
| Third | 2 | 1 | 9 | 9 |
| Mean at each time | 4 | 4 | 4 | — |
| Median at each time | 2 | 2 | 2 | — |

## Three legitimate summaries

The mean of the three run-specific peaks is 9. The peak of the pointwise means is 4. The peak of the pointwise medians is 2. The first answers how high an individual run peaks on average. The second concerns the highest point of the average curve. The third concerns a curve of pointwise medians.

A customer requesting a typical maximum could reasonably mean more than one of these. “Maximum”, “Mean”, a shared unit and a list of all operations would still leave the first two possibilities open. The ordering of operations carries meaning that is independently expressible without access to implementation.

## Where to preserve the distinction

Write the direct question in ordinary language in the CRS. Test more formal scope and ordering principally in the Refined CRS. Preserve the possibility that a commonly used result deserves a conventional name. Do not infer an entire sequence of internal operations from the description of the target.
