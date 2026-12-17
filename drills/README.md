[Interview guide](../README.md)

# Two coding drills

## Python • What failed most often?

Read a stream of JSON lines. Count integer HTTP statuses from 500 to 599 by service. Reject malformed JSON, missing or blank names, and statuses outside 100–599. Count rejected records separately. Keep memory proportional to the number of distinct services and the largest line.

```text
{"service":"api","status":502}
{"service":"api","status":200}
{"service":"web","status":503}
bad-json
{"service":"api","status":500}
```

Expected counts are api = 2, web = 1 and rejected = 1. Explain how to test 499, 500, 599 and 600. For untrusted logs, discuss line limits and high-cardinality labels.

## SQL • Which pipelines are still broken?

Given `runs(id, pipeline, started_at, status)` return pipelines whose latest run failed. Higher ID breaks a timestamp tie. Use a window function. Predict the error if the inner query filters out all successful runs.

| id | pipeline | started_at | status |
| --- | --- | --- | --- |
| 1 | load | 10 | failed |
| 2 | load | 11 | success |
| 3 | embed | 12 | success |
| 4 | embed | 12 | failed |

Only embed should be returned. Which index would you test if the table contained a billion records?

[Python reference](practice.py) · [SQL reference](latest.sql) · [Tests](test_practice.py)
