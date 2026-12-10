def activation_memory(seq_len: int, batch: int, hidden: int, heads: int, layers: int, recompute: str) -> dict:
    """
    Returns the activation bytes kept for backward per layer and in total.
    """
    if recompute=="none":
        perlayer=(34*seq_len*batch*hidden)+(5*heads*seq_len*seq_len*batch)
        total=perlayer*layers
    elif recompute=="selective":
        perlayer=34*seq_len*batch*hidden
        total=perlayer*layers
    else:
        perlayer=2*seq_len*batch*hidden
        total=perlayer*layers
    return {
        "per_layer_bytes":perlayer,
        "total_bytes":total
    }
