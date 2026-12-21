# 41 · B.6 · Uncertainty about which quantity?

| Question | Result to look for | Immediate concern |
| --- | --- | --- |
| Will this event occur? | Event probability or predictive law | Clinical outcome |
| How uncertain is the event probability? | Distribution or interval for the parameter | Underlying probability |
| How much would the estimate vary across study samples? | Sampling standard error | Statistical estimator under repeated sampling |
| How much numerical variation remains in the computed estimate? | Monte Carlo standard error (MCSE) | Finite simulation estimate |
| How far apart are the model results? | Range across named models | Specified collection of outputs |
| How far could a numerical answer be from its target? | Error bound with conditions | Approximation to a defined quantity |

## A fixed target and two simulation sizes

For independent Bernoulli trials, 800 successes in 1,000 runs and 80,000 in 100,000 both give 0.8. The plug-in MCSE is √[p(1−p) / n], where n is the number of runs. The values are 0.01265 and 0.001265. Increasing the run count one hundredfold reduces this error tenfold. The represented event retains probability estimate 0.8.

Correlated simulations require an appropriate account of dependence [W14]. More simulation can sharpen a numerical estimate while leaving the clinical evidence unchanged. Bias from an approximation, sampling of patients, model choice and uncertain clinical outcomes each call for separate evidence.
