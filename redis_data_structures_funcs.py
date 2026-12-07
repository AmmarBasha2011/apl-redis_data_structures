"""مولّد تلقائياً — مكتبة redis_data_structures لـ APL.

مكتبة redis_data_structures للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية redis_data_structures، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REDIS_DATA_STRUCTURES_FUNCS = {
    "ريديس_بيانات_ستروكتوريس_أساس_اتوميك_وبيراتيون": "redis_data_structures.base.atomic_operation",
    "ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور": "redis_data_structures.base.RedisDataStructure",
    "ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور_أغلق": "redis_data_structures.base.RedisDataStructure.close",
    "ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور_امسح": "redis_data_structures.base.RedisDataStructure.clear",
    "ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور_بيرسيست": "redis_data_structures.base.RedisDataStructure.persist",
    "ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور_جلب_ريجيستيريد_أنواع": "redis_data_structures.base.RedisDataStructure.get_registered_types",
    "ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور_جلب_مدة_حياة": "redis_data_structures.base.RedisDataStructure.get_ttl",
    "ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور_ريجيستير_أنواع": "redis_data_structures.base.RedisDataStructure.register_types",
    "ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور_ضبط_مدة_حياة": "redis_data_structures.base.RedisDataStructure.set_ttl",
    "ريديس_بيانات_ستروكتوريس_أساس_هاندل_وبيراتيون_خطأ": "redis_data_structures.base.handle_operation_error",
    "ريديس_بيانات_ستروكتوريس_إعداد_إعداد": "redis_data_structures.config.Config",
    "ريديس_بيانات_ستروكتوريس_إعداد_إعداد_إلى_قاموس": "redis_data_structures.config.Config.to_dict",
    "ريديس_بيانات_ستروكتوريس_إعداد_إعداد_فاليدات": "redis_data_structures.config.Config.validate",
    "ريديس_بيانات_ستروكتوريس_إعداد_إعداد_فروم_يامل": "redis_data_structures.config.Config.from_yaml",
    "ريديس_بيانات_ستروكتوريس_إعداد_إعداد_فروم_ينف": "redis_data_structures.config.Config.from_env",
    "ريديس_بيانات_ستروكتوريس_إعداد_بيانات_ستروكتور_إعداد": "redis_data_structures.config.DataStructureConfig",
    "ريديس_بيانات_ستروكتوريس_إعداد_ريديس_إعداد": "redis_data_structures.config.RedisConfig",
    "ريديس_بيانات_ستروكتوريس_إعداد_ريديس_إعداد_فاليدات": "redis_data_structures.config.RedisConfig.validate",
    "ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة": "redis_data_structures.lru_cache.LRUCache",
    "ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_احذف": "redis_data_structures.lru_cache.LRUCache.remove",
    "ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_اطّلع": "redis_data_structures.lru_cache.LRUCache.peek",
    "ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_امسح": "redis_data_structures.lru_cache.LRUCache.clear",
    "ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_بوت": "redis_data_structures.lru_cache.LRUCache.put",
    "ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_جلب": "redis_data_structures.lru_cache.LRUCache.get",
    "ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_جلب_الأقل_حديثاً_وردير": "redis_data_structures.lru_cache.LRUCache.get_lru_order",
    "ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_جلب_كل": "redis_data_structures.lru_cache.LRUCache.get_all",
    "ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_حجم": "redis_data_structures.lru_cache.LRUCache.size",
    "ريديس_بيانات_ستروكتوريس_بريوريتي_كويوي_بريوريتي_كويوي": "redis_data_structures.priority_queue.PriorityQueue",
    "ريديس_بيانات_ستروكتوريس_بريوريتي_كويوي_بريوريتي_كويوي_اسحب": "redis_data_structures.priority_queue.PriorityQueue.pop",
    "ريديس_بيانات_ستروكتوريس_بريوريتي_كويوي_بريوريتي_كويوي_اطّلع": "redis_data_structures.priority_queue.PriorityQueue.peek",
    "ريديس_بيانات_ستروكتوريس_بريوريتي_كويوي_بريوريتي_كويوي_امسح": "redis_data_structures.priority_queue.PriorityQueue.clear",
    "ريديس_بيانات_ستروكتوريس_بريوريتي_كويوي_بريوريتي_كويوي_بوش": "redis_data_structures.priority_queue.PriorityQueue.push",
    "ريديس_بيانات_ستروكتوريس_بريوريتي_كويوي_بريوريتي_كويوي_جلب_كل": "redis_data_structures.priority_queue.PriorityQueue.get_all",
    "ريديس_بيانات_ستروكتوريس_بريوريتي_كويوي_بريوريتي_كويوي_حجم": "redis_data_structures.priority_queue.PriorityQueue.size",
    "ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي": "redis_data_structures.bloom_filter.BloomFilter",
    "ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي_أضف": "redis_data_structures.bloom_filter.BloomFilter.add",
    "ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي_امسح": "redis_data_structures.bloom_filter.BloomFilter.clear",
    "ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي_جلب_هاش_قيم": "redis_data_structures.bloom_filter.BloomFilter.get_hash_values",
    "ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي_جلب_وبتيمال_حجم": "redis_data_structures.bloom_filter.BloomFilter.get_optimal_size",
    "ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي_جلب_وبتيمال_نوم_هاشيس": "redis_data_structures.bloom_filter.BloomFilter.get_optimal_num_hashes",
    "ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي_حجم": "redis_data_structures.bloom_filter.BloomFilter.size",
    "ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي_يحتوي": "redis_data_structures.bloom_filter.BloomFilter.contains",
    "ريديس_بيانات_ستروكتوريس_تري_تري": "redis_data_structures.trie.Trie",
    "ريديس_بيانات_ستروكتوريس_تري_تري_أدرج": "redis_data_structures.trie.Trie.insert",
    "ريديس_بيانات_ستروكتوريس_تري_تري_احذف": "redis_data_structures.trie.Trie.delete",
    "ريديس_بيانات_ستروكتوريس_تري_تري_امسح": "redis_data_structures.trie.Trie.clear",
    "ريديس_بيانات_ستروكتوريس_تري_تري_جلب_كل_كلمات": "redis_data_structures.trie.Trie.get_all_words",
    "ريديس_بيانات_ستروكتوريس_تري_تري_حجم": "redis_data_structures.trie.Trie.size",
    "ريديس_بيانات_ستروكتوريس_تري_تري_ستارتس_ويث": "redis_data_structures.trie.Trie.starts_with",
    "ريديس_بيانات_ستروكتوريس_تري_تري_سيرتش": "redis_data_structures.trie.Trie.search",
    "ريديس_بيانات_ستروكتوريس_تسجيل_سيتوب_تسجيل": "redis_data_structures.logging.setup_logging",
    "ريديس_بيانات_ستروكتوريس_جراف_جراف": "redis_data_structures.graph.Graph",
    "ريديس_بيانات_ستروكتوريس_جراف_جراف_أضف_فيرتيكس": "redis_data_structures.graph.Graph.add_vertex",
    "ريديس_بيانات_ستروكتوريس_جراف_جراف_أضف_يدج": "redis_data_structures.graph.Graph.add_edge",
    "ريديس_بيانات_ستروكتوريس_جراف_جراف_احذف_فيرتيكس": "redis_data_structures.graph.Graph.remove_vertex",
    "ريديس_بيانات_ستروكتوريس_جراف_جراف_احذف_يدج": "redis_data_structures.graph.Graph.remove_edge",
    "ريديس_بيانات_ستروكتوريس_جراف_جراف_امسح": "redis_data_structures.graph.Graph.clear",
    "ريديس_بيانات_ستروكتوريس_جراف_جراف_جلب_فيرتيسيس": "redis_data_structures.graph.Graph.get_vertices",
    "ريديس_بيانات_ستروكتوريس_جراف_جراف_جلب_فيرتيكس_بيانات": "redis_data_structures.graph.Graph.get_vertex_data",
    "ريديس_بيانات_ستروكتوريس_جراف_جراف_جلب_نيغبورس": "redis_data_structures.graph.Graph.get_neighbors",
    "ريديس_بيانات_ستروكتوريس_جراف_جراف_جلب_يدج_ويغت": "redis_data_structures.graph.Graph.get_edge_weight",
    "ريديس_بيانات_ستروكتوريس_جراف_جراف_فيرتيكس_يكسيستس": "redis_data_structures.graph.Graph.vertex_exists",
    "ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي": "redis_data_structures.deque.Deque",
    "ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي_اسحب_باك": "redis_data_structures.deque.Deque.pop_back",
    "ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي_اسحب_فرونت": "redis_data_structures.deque.Deque.pop_front",
    "ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي_اطّلع_باك": "redis_data_structures.deque.Deque.peek_back",
    "ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي_اطّلع_فرونت": "redis_data_structures.deque.Deque.peek_front",
    "ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي_بوش_باك": "redis_data_structures.deque.Deque.push_back",
    "ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي_بوش_فرونت": "redis_data_structures.deque.Deque.push_front",
    "ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي_حجم": "redis_data_structures.deque.Deque.size",
    "ريديس_بيانات_ستروكتوريس_رينج_بوفير_رينج_بوفير": "redis_data_structures.ring_buffer.RingBuffer",
    "ريديس_بيانات_ستروكتوريس_رينج_بوفير_رينج_بوفير_امسح": "redis_data_structures.ring_buffer.RingBuffer.clear",
    "ريديس_بيانات_ستروكتوريس_رينج_بوفير_رينج_بوفير_بوش": "redis_data_structures.ring_buffer.RingBuffer.push",
    "ريديس_بيانات_ستروكتوريس_رينج_بوفير_رينج_بوفير_جلب_كل": "redis_data_structures.ring_buffer.RingBuffer.get_all",
    "ريديس_بيانات_ستروكتوريس_رينج_بوفير_رينج_بوفير_جلب_كورينت_بوسيتيون": "redis_data_structures.ring_buffer.RingBuffer.get_current_position",
    "ريديس_بيانات_ستروكتوريس_رينج_بوفير_رينج_بوفير_جلب_لاتيست": "redis_data_structures.ring_buffer.RingBuffer.get_latest",
    "ريديس_بيانات_ستروكتوريس_رينج_بوفير_رينج_بوفير_حجم": "redis_data_structures.ring_buffer.RingBuffer.size",
    "ريديس_بيانات_ستروكتوريس_ستاك_ستاك": "redis_data_structures.stack.Stack",
    "ريديس_بيانات_ستروكتوريس_ستاك_ستاك_اسحب": "redis_data_structures.stack.Stack.pop",
    "ريديس_بيانات_ستروكتوريس_ستاك_ستاك_اطّلع": "redis_data_structures.stack.Stack.peek",
    "ريديس_بيانات_ستروكتوريس_ستاك_ستاك_امسح": "redis_data_structures.stack.Stack.clear",
    "ريديس_بيانات_ستروكتوريس_ستاك_ستاك_بوش": "redis_data_structures.stack.Stack.push",
    "ريديس_بيانات_ستروكتوريس_ستاك_ستاك_حجم": "redis_data_structures.stack.Stack.size",
    "ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزابل_نوع": "redis_data_structures.serializer.SerializableType",
    "ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزابل_نوع_إلى_قاموس": "redis_data_structures.serializer.SerializableType.to_dict",
    "ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزابل_نوع_فروم_قاموس": "redis_data_structures.serializer.SerializableType.from_dict",
    "ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير": "redis_data_structures.serializer.Serializer",
    "ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير_جلب_ريجيستيريد_أنواع": "redis_data_structures.serializer.Serializer.get_registered_types",
    "ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير_ديسيرياليز": "redis_data_structures.serializer.Serializer.deserialize",
    "ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير_سيرياليز": "redis_data_structures.serializer.Serializer.serialize",
    "ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير_هل_ريديس_مفتاح_اكسيبتابل_نوع": "redis_data_structures.serializer.Serializer.is_redis_key_acceptable_type",
    "ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير_هل_كومبريسيد": "redis_data_structures.serializer.Serializer.is_compressed",
    "ريديس_بيانات_ستروكتوريس_سيرياليزير_نوع_ريجيستري": "redis_data_structures.serializer.TypeRegistry",
    "ريديس_بيانات_ستروكتوريس_سيرياليزير_نوع_ريجيستري_جلب": "redis_data_structures.serializer.TypeRegistry.get",
    "ريديس_بيانات_ستروكتوريس_سيرياليزير_نوع_ريجيستري_ريجيستير": "redis_data_structures.serializer.TypeRegistry.register",
    "ريديس_بيانات_ستروكتوريس_ضبط_ضبط": "redis_data_structures.set.Set",
    "ريديس_بيانات_ستروكتوريس_ضبط_ضبط_أضف": "redis_data_structures.set.Set.add",
    "ريديس_بيانات_ستروكتوريس_ضبط_ضبط_احذف": "redis_data_structures.set.Set.remove",
    "ريديس_بيانات_ستروكتوريس_ضبط_ضبط_اسحب": "redis_data_structures.set.Set.pop",
    "ريديس_بيانات_ستروكتوريس_ضبط_ضبط_امسح": "redis_data_structures.set.Set.clear",
    "ريديس_بيانات_ستروكتوريس_ضبط_ضبط_حجم": "redis_data_structures.set.Set.size",
    "ريديس_بيانات_ستروكتوريس_ضبط_ضبط_ميمبيرس": "redis_data_structures.set.Set.members",
    "ريديس_بيانات_ستروكتوريس_ضبط_ضبط_يحتوي": "redis_data_structures.set.Set.contains",
    "ريديس_بيانات_ستروكتوريس_قاموس_قاموس": "redis_data_structures.dict.Dict",
    "ريديس_بيانات_ستروكتوريس_قاموس_قاموس_إلى_قاموس": "redis_data_structures.dict.Dict.to_dict",
    "ريديس_بيانات_ستروكتوريس_قاموس_قاموس_احذف": "redis_data_structures.dict.Dict.delete",
    "ريديس_بيانات_ستروكتوريس_قاموس_قاموس_امسح": "redis_data_structures.dict.Dict.clear",
    "ريديس_بيانات_ستروكتوريس_قاموس_قاموس_جلب": "redis_data_structures.dict.Dict.get",
    "ريديس_بيانات_ستروكتوريس_قاموس_قاموس_حجم": "redis_data_structures.dict.Dict.size",
    "ريديس_بيانات_ستروكتوريس_قاموس_قاموس_ضبط": "redis_data_structures.dict.Dict.set",
    "ريديس_بيانات_ستروكتوريس_قاموس_قاموس_عناصر": "redis_data_structures.dict.Dict.items",
    "ريديس_بيانات_ستروكتوريس_قاموس_قاموس_قيم": "redis_data_structures.dict.Dict.values",
    "ريديس_بيانات_ستروكتوريس_قاموس_قاموس_مفاتيح": "redis_data_structures.dict.Dict.keys",
    "ريديس_بيانات_ستروكتوريس_قاموس_قاموس_يكسيستس": "redis_data_structures.dict.Dict.exists",
    "ريديس_بيانات_ستروكتوريس_كونيكتيون_كونيكتيون_ماناجير": "redis_data_structures.connection.ConnectionManager",
    "ريديس_بيانات_ستروكتوريس_كونيكتيون_كونيكتيون_ماناجير_أغلق": "redis_data_structures.connection.ConnectionManager.close",
    "ريديس_بيانات_ستروكتوريس_كونيكتيون_كونيكتيون_ماناجير_بيبيلين": "redis_data_structures.connection.ConnectionManager.pipeline",
    "ريديس_بيانات_ستروكتوريس_كونيكتيون_كونيكتيون_ماناجير_هيلث_تشيك": "redis_data_structures.connection.ConnectionManager.health_check",
    "ريديس_بيانات_ستروكتوريس_كونيكتيون_كونيكتيون_ماناجير_يكسيكوت": "redis_data_structures.connection.ConnectionManager.execute",
    "ريديس_بيانات_ستروكتوريس_كويوي_كويوي": "redis_data_structures.queue.Queue",
    "ريديس_بيانات_ستروكتوريس_كويوي_كويوي_اسحب": "redis_data_structures.queue.Queue.pop",
    "ريديس_بيانات_ستروكتوريس_كويوي_كويوي_اطّلع": "redis_data_structures.queue.Queue.peek",
    "ريديس_بيانات_ستروكتوريس_كويوي_كويوي_امسح": "redis_data_structures.queue.Queue.clear",
    "ريديس_بيانات_ستروكتوريس_كويوي_كويوي_بوش": "redis_data_structures.queue.Queue.push",
    "ريديس_بيانات_ستروكتوريس_كويوي_كويوي_حجم": "redis_data_structures.queue.Queue.size",
    "ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق": "redis_data_structures.hash_map.HashMap",
    "ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_احذف": "redis_data_structures.hash_map.HashMap.delete",
    "ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_امسح": "redis_data_structures.hash_map.HashMap.clear",
    "ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_جلب": "redis_data_structures.hash_map.HashMap.get",
    "ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_جلب_كل": "redis_data_structures.hash_map.HashMap.get_all",
    "ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_جلب_مفاتيح": "redis_data_structures.hash_map.HashMap.get_keys",
    "ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_حجم": "redis_data_structures.hash_map.HashMap.size",
    "ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_ضبط": "redis_data_structures.hash_map.HashMap.set",
    "ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_عناصر": "redis_data_structures.hash_map.HashMap.items",
    "ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_قيم": "redis_data_structures.hash_map.HashMap.values",
    "ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_مفاتيح": "redis_data_structures.hash_map.HashMap.keys",
    "ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_يكسيستس": "redis_data_structures.hash_map.HashMap.exists",
    "ريديس_بيانات_ستروكتوريس_هيلث_تشيك_ريديس_كونيكتيون": "redis_data_structures.health.check_redis_connection",
    "ريديس_بيانات_ستروكتوريس_هيلث_جلب_ريديس_ميتريكس": "redis_data_structures.health.get_redis_metrics",
    "ريديس_بيانات_ستروكتوريس_يكسيبتيونس_ريديس_بيانات_ستروكتور_خطأ": "redis_data_structures.exceptions.RedisDataStructureError",
    "ريديس_بيانات_ستروكتوريس_يكسيبتيونس_ريديس_كونيكتيون_خطأ": "redis_data_structures.exceptions.RedisConnectionError",
    "ريديس_بيانات_ستروكتوريس_يكسيبتيونس_سيركويت_بريكير_خطأ": "redis_data_structures.exceptions.CircuitBreakerError",
    "ريديس_بيانات_ستروكتوريس_يكسيبتيونس_سيرياليزاتيون_خطأ": "redis_data_structures.exceptions.SerializationError",
    "ريديس_بيانات_ستروكتوريس_يكسيبتيونس_فاليداتيون_خطأ": "redis_data_structures.exceptions.ValidationError",
    "ريديس_بيانات_ستروكتوريس_يكسيبتيونس_كاباسيتي_خطأ": "redis_data_structures.exceptions.CapacityError",
    "ريديس_بيانات_ستروكتوريس_يكسيبتيونس_كونفيجوراتيون_خطأ": "redis_data_structures.exceptions.ConfigurationError",
    "ريديس_بيانات_ستروكتوريس_يكسيبتيونس_مهلة_خطأ": "redis_data_structures.exceptions.TimeoutError",
    "ريديس_بيانات_ستروكتوريس_يكسيبتيونس_نوع_ريجيستري_خطأ": "redis_data_structures.exceptions.TypeRegistryError",
    "ريديس_بيانات_ستروكتوريس_يكسيبتيونس_وبيراتيون_خطأ": "redis_data_structures.exceptions.OperationError",
}

REDIS_DATA_STRUCTURES_CONSTS = {
    "ريديس_بيانات_ستروكتوريس_أساس_بيدانتيك_افيلابل": "redis_data_structures.base.PYDANTIC_AVAILABLE",
    "ريديس_بيانات_ستروكتوريس_سيرياليزير_بيدانتيك_افيلابل": "redis_data_structures.serializer.PYDANTIC_AVAILABLE",
    "ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير_كومبريسيون_ماركير": "redis_data_structures.serializer.Serializer.COMPRESSION_MARKER",
    "ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير_كومبريسيون_ماركير_LEN": "redis_data_structures.serializer.Serializer.COMPRESSION_MARKER_LEN",
}

IMPORT_MODULES = ['redis_data_structures', 'redis_data_structures.base', 'redis_data_structures.bloom_filter', 'redis_data_structures.config', 'redis_data_structures.connection', 'redis_data_structures.deque', 'redis_data_structures.dict', 'redis_data_structures.exceptions', 'redis_data_structures.graph', 'redis_data_structures.hash_map', 'redis_data_structures.health', 'redis_data_structures.logging', 'redis_data_structures.lru_cache', 'redis_data_structures.priority_queue', 'redis_data_structures.queue', 'redis_data_structures.ring_buffer', 'redis_data_structures.serializer', 'redis_data_structures.set', 'redis_data_structures.stack', 'redis_data_structures.trie']
IMPORT_CHECK = r"(?<![\w.])(?:redis_data_structures)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REDIS_DATA_STRUCTURES_HELP = [
    "# redis_data_structures - مكتبة redis_data_structures للغة APL",
]

_REDIS_DATA_STRUCTURES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _redis_data_structures_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REDIS_DATA_STRUCTURES_CONSTS:
        return REDIS_DATA_STRUCTURES_CONSTS[word]
    if word in REDIS_DATA_STRUCTURES_FUNCS:
        return REDIS_DATA_STRUCTURES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REDIS_DATA_STRUCTURES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REDIS_DATA_STRUCTURES_TOKEN.sub(_redis_data_structures_replace, text)
