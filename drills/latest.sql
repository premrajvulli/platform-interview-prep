WITH ranked AS (
    SELECT pipeline, status,
           ROW_NUMBER() OVER (
               PARTITION BY pipeline ORDER BY started_at DESC, id DESC
           ) AS position
    FROM runs
)
SELECT pipeline FROM ranked
WHERE position = 1 AND status = 'failed'
ORDER BY pipeline;
