import redis

cache = redis.Redis(

    host="localhost",

    port=6379,

    decode_responses=True,

    socket_timeout=0.1,

    socket_connect_timeout=0.1,

    retry_on_timeout=False

)


def invalidate_trek_cache():
    """
    Clears all trek lists and dynamic search queries from Redis cache.
    """
    try:
        cache.delete("open_treks")
        cache.delete("all_treks")
        # Invalidate dynamic search cache keys
        search_keys = cache.keys("search:*")
        if search_keys:
            cache.delete(*search_keys)
        print("Trek cache invalidated successfully.")
    except Exception as e:
        print("Failed to invalidate trek cache:", e)