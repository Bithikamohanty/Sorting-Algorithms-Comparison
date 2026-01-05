from typing import Callable, Dict, Any, List


def run_single_benchmark(
    algorithm,
    data_generator: Callable[..., List[int]],
    n: int,
    distribution_name: str,
    **generator_kwargs
) -> Dict[str, Any]:
    """
    Run a single algorithm on a single dataset and collect metrics.
    """

    # 1. Generate data
    data = data_generator(n, **generator_kwargs)

    # 2. Run algorithm (metrics + timing handled internally)
    metrics = algorithm.run(data)

    # 3. Attach experiment metadata
    metrics["distribution"] = distribution_name
    metrics["n"] = n

    return metrics
