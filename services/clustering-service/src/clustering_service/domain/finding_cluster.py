from dataclasses import dataclass, field

@dataclass
class FindingCluster:
    finding_ids: list[int]
    topic_label: str = 'Unlabeled Cluster'
    sample_claims: list[str] = field(default_factory=list)
