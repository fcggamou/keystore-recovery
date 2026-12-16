def test_combine():
    from shard_recovery.combine import combine
    assert combine(["ab", "cd"]) == "abcd"
