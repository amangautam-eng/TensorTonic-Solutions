def training_memory(num_params: int, setup: str) -> dict:
    """
    Returns the bytes of weights, gradients, optimizer state, and their total.
    """
    names=["fp32_sgd","fp32_momentum","fp32_adam","mixed_adam","frozen_bf16"]
    val=[{
        "weight":4,
        "gradint":4,
        "optimizer":0
    },
    {
        "weight":4,
        "gradint":4,
        "optimizer":4
    },
    {
        "weight":4,
        "gradint":4,
        "optimizer":8
    },
    {
        "weight":2,
        "gradint":2,
        "optimizer":12
    },
    {
        "weight":2,
        "gradint":0,
        "optimizer":0
    }
    ]
    i=names.index(setup)
    w=num_params*val[i]["weight"]
    g=num_params*val[i]["gradint"]
    o=num_params*val[i]["optimizer"]

    return {
        "weights":w,
        "gradients":g,
        "optimizer":o,
        "total":w+g+o
    }