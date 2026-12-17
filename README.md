# Platform engineering interview practice

Practice explaining how to diagnose a problem, choose an intervention and verify recovery. Each question has a hidden answer and a follow-up. The examples use synthetic data.

| Choose a round | What to practise |
| --- | --- |
| [DevSecOps guide](devsecops/README.md) | Six chapters, a Kubernetes manifest and a release policy drill |
| [Linux, Docker and Kubernetes](topics/operations.md) | Distinguish a bad rollout from a routing or capacity problem |
| [Cloud, delivery and security](topics/cloud-delivery.md) | Explain change control, AWS, Terraform, CI/CD and rollback |
| [AI infrastructure and data](topics/ai-data.md) | Diagnose inference, retrieval, Airflow and database incidents |
| [Python and SQL](drills/README.md) | Count failures from logs and identify pipelines still failing |
| [Mock interview](mock.md) | Give a short project walkthrough and defend an architecture |
| [84 system design exercises](design-practice/ROADMAP.md) | Work from an HTTP request through HLD and LLD |

## Quick start

Use Python 3.10+ with SQLite. Run from the repository root.

```bash
python3 -m drills.practice
python3 -m unittest discover -v
python3 -m unittest discover -s design-practice -v
python3 design-practice/study.py status
```

To practise without looking at the solution, open [the exercise brief](drills/README.md) before running the demo. Keep personal notes and real interview feedback in the ignored `private/` folder. Use only invented logs and anonymized stories in tracked files.
