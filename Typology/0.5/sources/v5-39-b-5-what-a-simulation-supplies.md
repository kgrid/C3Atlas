# 39 · B.5 · What a simulation supplies

A simulation run is an exercise. Its returned representation might be a trajectory, a record, a dataset or a statistic. Identify the result the customer receives before deciding how to describe the simulation.

| Offering | Immediate result | Further question |
| --- | --- | --- |
| One simulated course | Time-indexed trajectory | Which scenario and time scale does it represent? |
| Many simulated courses | Dataset of courses | Are run identities, subject identities and times preserved? |
| Synthetic patient records | Dataset | What does each record stand for, and what relations among records are promised? |
| Summary across trials | Estimate of a trial property | Does the summary refer to the simulated collection or the modeled trial design? |
| Simulation used internally | Whatever result is promised | Is any simulation output actually offered? |

## Realized examples

The mstate sampling functions illustrate the difference between simulated sequences and state summaries [W11]. Synthea produces synthetic patient records [W12]. A trial simulation study reports repeated datasets under scenarios, with 40,000 datasets of 1,200 participants per scenario in the worked comparison [W13]. The participant, trial dataset and across-trial frequency have distinct units.

The controlling interpretation of the generated collection here is Dataset. Preserve Record and Dataset as candidates, testing their placement as GCRTs or structural descriptions. Keep both Synthetic and Simulated available. A synthetic dataset can represent invented records without representing a modeled temporal course. Revisit Generation and related alternatives in 12C.1e.
