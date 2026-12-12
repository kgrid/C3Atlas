# API discovery methods and lineage

The expanded API discovery run completed on 2026-12-09 using utility version 2.0.0 and 66 saved query definitions. The run recorded 2019 requests, returned a complete status, and produced a broad candidate inventory of 75,136 unique LOINC identifiers. The observed release was LOINC 2.83. The 66-query configuration is included in the LOINC API Search Knowledge Object.

The subsequent refinement (utility 2.1.0), Component–Property characterization (2.2.0), and screening (2.3.0) were offline operations on the saved run and local LOINC 2.83 release data; they were not new API searches. Refinement produced 10,516 candidate identifiers. Screening assigned 9,288 retained, 1,168 set-aside, and 60 excluded dispositions.

The crate contains sanitized run summaries, aggregate outputs, and identifier-only membership lists. It excludes API response bodies and full term or Part records. Repeating the original API retrieval requires API access and credentials; repeating record-based refinement or screening requires access to the cited LOINC release.
