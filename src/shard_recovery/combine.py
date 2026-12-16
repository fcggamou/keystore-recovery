def combine(shards):
    return "".join(s.strip() for s in shards if s.strip())
