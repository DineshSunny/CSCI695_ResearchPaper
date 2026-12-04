SELECT version();
SHOW shared_buffers;
SHOW work_mem;
SHOW max_parallel_workers_per_gather;
SHOW random_page_cost;
SHOW effective_cache_size;

SELECT
    pg_size_pretty(pg_table_size('trips')) AS table_size,
    pg_size_pretty(pg_indexes_size('trips')) AS indexes_size;