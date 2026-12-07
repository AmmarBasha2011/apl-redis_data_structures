# مكتبة redis_data_structures للغة APL

مكتبة redis_data_structures للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `redis_data_structures`.

## التثبيت

```
عمار مكتبة تحميل redis_data_structures
```

أو من داخل مشروعك:

```apl
استورد redis_data_structures
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `redis_data_structures`، فلازم تكون متسطبة:

```
pip install redis-data-structures
```

## الكلمات اللي بتضيفها

**153 عنصراً عربياً** (الدوال: 149، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريديس_بيانات_ستروكتوريس_أساس_اتوميك_وبيراتيون` | `redis_data_structures.base.atomic_operation` | دالة |
| `ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور` | `redis_data_structures.base.RedisDataStructure` | دالة |
| `ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور_أغلق` | `redis_data_structures.base.RedisDataStructure.close` | دالة |
| `ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور_امسح` | `redis_data_structures.base.RedisDataStructure.clear` | دالة |
| `ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور_بيرسيست` | `redis_data_structures.base.RedisDataStructure.persist` | دالة |
| `ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور_جلب_ريجيستيريد_أنواع` | `redis_data_structures.base.RedisDataStructure.get_registered_types` | دالة |
| `ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور_جلب_مدة_حياة` | `redis_data_structures.base.RedisDataStructure.get_ttl` | دالة |
| `ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور_ريجيستير_أنواع` | `redis_data_structures.base.RedisDataStructure.register_types` | دالة |
| `ريديس_بيانات_ستروكتوريس_أساس_ريديس_بيانات_ستروكتور_ضبط_مدة_حياة` | `redis_data_structures.base.RedisDataStructure.set_ttl` | دالة |
| `ريديس_بيانات_ستروكتوريس_أساس_هاندل_وبيراتيون_خطأ` | `redis_data_structures.base.handle_operation_error` | دالة |
| `ريديس_بيانات_ستروكتوريس_إعداد_إعداد` | `redis_data_structures.config.Config` | دالة |
| `ريديس_بيانات_ستروكتوريس_إعداد_إعداد_إلى_قاموس` | `redis_data_structures.config.Config.to_dict` | دالة |
| `ريديس_بيانات_ستروكتوريس_إعداد_إعداد_فاليدات` | `redis_data_structures.config.Config.validate` | دالة |
| `ريديس_بيانات_ستروكتوريس_إعداد_إعداد_فروم_يامل` | `redis_data_structures.config.Config.from_yaml` | دالة |
| `ريديس_بيانات_ستروكتوريس_إعداد_إعداد_فروم_ينف` | `redis_data_structures.config.Config.from_env` | دالة |
| `ريديس_بيانات_ستروكتوريس_إعداد_بيانات_ستروكتور_إعداد` | `redis_data_structures.config.DataStructureConfig` | دالة |
| `ريديس_بيانات_ستروكتوريس_إعداد_ريديس_إعداد` | `redis_data_structures.config.RedisConfig` | دالة |
| `ريديس_بيانات_ستروكتوريس_إعداد_ريديس_إعداد_فاليدات` | `redis_data_structures.config.RedisConfig.validate` | دالة |
| `ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة` | `redis_data_structures.lru_cache.LRUCache` | دالة |
| `ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_احذف` | `redis_data_structures.lru_cache.LRUCache.remove` | دالة |
| `ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_اطّلع` | `redis_data_structures.lru_cache.LRUCache.peek` | دالة |
| `ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_امسح` | `redis_data_structures.lru_cache.LRUCache.clear` | دالة |
| `ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_بوت` | `redis_data_structures.lru_cache.LRUCache.put` | دالة |
| `ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_جلب` | `redis_data_structures.lru_cache.LRUCache.get` | دالة |
| `ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_جلب_الأقل_حديثاً_وردير` | `redis_data_structures.lru_cache.LRUCache.get_lru_order` | دالة |
| `ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_جلب_كل` | `redis_data_structures.lru_cache.LRUCache.get_all` | دالة |
| `ريديس_بيانات_ستروكتوريس_الأقل_حديثاً_ذاكرة_مؤقتة_LRU_ذاكرة_مؤقتة_حجم` | `redis_data_structures.lru_cache.LRUCache.size` | دالة |
| `ريديس_بيانات_ستروكتوريس_بريوريتي_كويوي_بريوريتي_كويوي` | `redis_data_structures.priority_queue.PriorityQueue` | دالة |
| `ريديس_بيانات_ستروكتوريس_بريوريتي_كويوي_بريوريتي_كويوي_اسحب` | `redis_data_structures.priority_queue.PriorityQueue.pop` | دالة |
| `ريديس_بيانات_ستروكتوريس_بريوريتي_كويوي_بريوريتي_كويوي_اطّلع` | `redis_data_structures.priority_queue.PriorityQueue.peek` | دالة |
| `ريديس_بيانات_ستروكتوريس_بريوريتي_كويوي_بريوريتي_كويوي_امسح` | `redis_data_structures.priority_queue.PriorityQueue.clear` | دالة |
| `ريديس_بيانات_ستروكتوريس_بريوريتي_كويوي_بريوريتي_كويوي_بوش` | `redis_data_structures.priority_queue.PriorityQueue.push` | دالة |
| `ريديس_بيانات_ستروكتوريس_بريوريتي_كويوي_بريوريتي_كويوي_جلب_كل` | `redis_data_structures.priority_queue.PriorityQueue.get_all` | دالة |
| `ريديس_بيانات_ستروكتوريس_بريوريتي_كويوي_بريوريتي_كويوي_حجم` | `redis_data_structures.priority_queue.PriorityQueue.size` | دالة |
| `ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي` | `redis_data_structures.bloom_filter.BloomFilter` | دالة |
| `ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي_أضف` | `redis_data_structures.bloom_filter.BloomFilter.add` | دالة |
| `ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي_امسح` | `redis_data_structures.bloom_filter.BloomFilter.clear` | دالة |
| `ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي_جلب_هاش_قيم` | `redis_data_structures.bloom_filter.BloomFilter.get_hash_values` | دالة |
| `ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي_جلب_وبتيمال_حجم` | `redis_data_structures.bloom_filter.BloomFilter.get_optimal_size` | دالة |
| `ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي_جلب_وبتيمال_نوم_هاشيس` | `redis_data_structures.bloom_filter.BloomFilter.get_optimal_num_hashes` | دالة |
| `ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي_حجم` | `redis_data_structures.bloom_filter.BloomFilter.size` | دالة |
| `ريديس_بيانات_ستروكتوريس_بلوم_صفّي_بلوم_صفّي_يحتوي` | `redis_data_structures.bloom_filter.BloomFilter.contains` | دالة |
| `ريديس_بيانات_ستروكتوريس_تري_تري` | `redis_data_structures.trie.Trie` | دالة |
| `ريديس_بيانات_ستروكتوريس_تري_تري_أدرج` | `redis_data_structures.trie.Trie.insert` | دالة |
| `ريديس_بيانات_ستروكتوريس_تري_تري_احذف` | `redis_data_structures.trie.Trie.delete` | دالة |
| `ريديس_بيانات_ستروكتوريس_تري_تري_امسح` | `redis_data_structures.trie.Trie.clear` | دالة |
| `ريديس_بيانات_ستروكتوريس_تري_تري_جلب_كل_كلمات` | `redis_data_structures.trie.Trie.get_all_words` | دالة |
| `ريديس_بيانات_ستروكتوريس_تري_تري_حجم` | `redis_data_structures.trie.Trie.size` | دالة |
| `ريديس_بيانات_ستروكتوريس_تري_تري_ستارتس_ويث` | `redis_data_structures.trie.Trie.starts_with` | دالة |
| `ريديس_بيانات_ستروكتوريس_تري_تري_سيرتش` | `redis_data_structures.trie.Trie.search` | دالة |
| `ريديس_بيانات_ستروكتوريس_تسجيل_سيتوب_تسجيل` | `redis_data_structures.logging.setup_logging` | دالة |
| `ريديس_بيانات_ستروكتوريس_جراف_جراف` | `redis_data_structures.graph.Graph` | دالة |
| `ريديس_بيانات_ستروكتوريس_جراف_جراف_أضف_فيرتيكس` | `redis_data_structures.graph.Graph.add_vertex` | دالة |
| `ريديس_بيانات_ستروكتوريس_جراف_جراف_أضف_يدج` | `redis_data_structures.graph.Graph.add_edge` | دالة |
| `ريديس_بيانات_ستروكتوريس_جراف_جراف_احذف_فيرتيكس` | `redis_data_structures.graph.Graph.remove_vertex` | دالة |
| `ريديس_بيانات_ستروكتوريس_جراف_جراف_احذف_يدج` | `redis_data_structures.graph.Graph.remove_edge` | دالة |
| `ريديس_بيانات_ستروكتوريس_جراف_جراف_امسح` | `redis_data_structures.graph.Graph.clear` | دالة |
| `ريديس_بيانات_ستروكتوريس_جراف_جراف_جلب_فيرتيسيس` | `redis_data_structures.graph.Graph.get_vertices` | دالة |
| `ريديس_بيانات_ستروكتوريس_جراف_جراف_جلب_فيرتيكس_بيانات` | `redis_data_structures.graph.Graph.get_vertex_data` | دالة |
| `ريديس_بيانات_ستروكتوريس_جراف_جراف_جلب_نيغبورس` | `redis_data_structures.graph.Graph.get_neighbors` | دالة |
| `ريديس_بيانات_ستروكتوريس_جراف_جراف_جلب_يدج_ويغت` | `redis_data_structures.graph.Graph.get_edge_weight` | دالة |
| `ريديس_بيانات_ستروكتوريس_جراف_جراف_فيرتيكس_يكسيستس` | `redis_data_structures.graph.Graph.vertex_exists` | دالة |
| `ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي` | `redis_data_structures.deque.Deque` | دالة |
| `ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي_اسحب_باك` | `redis_data_structures.deque.Deque.pop_back` | دالة |
| `ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي_اسحب_فرونت` | `redis_data_structures.deque.Deque.pop_front` | دالة |
| `ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي_اطّلع_باك` | `redis_data_structures.deque.Deque.peek_back` | دالة |
| `ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي_اطّلع_فرونت` | `redis_data_structures.deque.Deque.peek_front` | دالة |
| `ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي_بوش_باك` | `redis_data_structures.deque.Deque.push_back` | دالة |
| `ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي_بوش_فرونت` | `redis_data_structures.deque.Deque.push_front` | دالة |
| `ريديس_بيانات_ستروكتوريس_ديكوي_ديكوي_حجم` | `redis_data_structures.deque.Deque.size` | دالة |
| `ريديس_بيانات_ستروكتوريس_رينج_بوفير_رينج_بوفير` | `redis_data_structures.ring_buffer.RingBuffer` | دالة |
| `ريديس_بيانات_ستروكتوريس_رينج_بوفير_رينج_بوفير_امسح` | `redis_data_structures.ring_buffer.RingBuffer.clear` | دالة |
| `ريديس_بيانات_ستروكتوريس_رينج_بوفير_رينج_بوفير_بوش` | `redis_data_structures.ring_buffer.RingBuffer.push` | دالة |
| `ريديس_بيانات_ستروكتوريس_رينج_بوفير_رينج_بوفير_جلب_كل` | `redis_data_structures.ring_buffer.RingBuffer.get_all` | دالة |
| `ريديس_بيانات_ستروكتوريس_رينج_بوفير_رينج_بوفير_جلب_كورينت_بوسيتيون` | `redis_data_structures.ring_buffer.RingBuffer.get_current_position` | دالة |
| `ريديس_بيانات_ستروكتوريس_رينج_بوفير_رينج_بوفير_جلب_لاتيست` | `redis_data_structures.ring_buffer.RingBuffer.get_latest` | دالة |
| `ريديس_بيانات_ستروكتوريس_رينج_بوفير_رينج_بوفير_حجم` | `redis_data_structures.ring_buffer.RingBuffer.size` | دالة |
| `ريديس_بيانات_ستروكتوريس_ستاك_ستاك` | `redis_data_structures.stack.Stack` | دالة |
| `ريديس_بيانات_ستروكتوريس_ستاك_ستاك_اسحب` | `redis_data_structures.stack.Stack.pop` | دالة |
| `ريديس_بيانات_ستروكتوريس_ستاك_ستاك_اطّلع` | `redis_data_structures.stack.Stack.peek` | دالة |
| `ريديس_بيانات_ستروكتوريس_ستاك_ستاك_امسح` | `redis_data_structures.stack.Stack.clear` | دالة |
| `ريديس_بيانات_ستروكتوريس_ستاك_ستاك_بوش` | `redis_data_structures.stack.Stack.push` | دالة |
| `ريديس_بيانات_ستروكتوريس_ستاك_ستاك_حجم` | `redis_data_structures.stack.Stack.size` | دالة |
| `ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزابل_نوع` | `redis_data_structures.serializer.SerializableType` | دالة |
| `ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزابل_نوع_إلى_قاموس` | `redis_data_structures.serializer.SerializableType.to_dict` | دالة |
| `ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزابل_نوع_فروم_قاموس` | `redis_data_structures.serializer.SerializableType.from_dict` | دالة |
| `ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير` | `redis_data_structures.serializer.Serializer` | دالة |
| `ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير_جلب_ريجيستيريد_أنواع` | `redis_data_structures.serializer.Serializer.get_registered_types` | دالة |
| `ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير_ديسيرياليز` | `redis_data_structures.serializer.Serializer.deserialize` | دالة |
| `ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير_سيرياليز` | `redis_data_structures.serializer.Serializer.serialize` | دالة |
| `ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير_هل_ريديس_مفتاح_اكسيبتابل_نوع` | `redis_data_structures.serializer.Serializer.is_redis_key_acceptable_type` | دالة |
| `ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير_هل_كومبريسيد` | `redis_data_structures.serializer.Serializer.is_compressed` | دالة |
| `ريديس_بيانات_ستروكتوريس_سيرياليزير_نوع_ريجيستري` | `redis_data_structures.serializer.TypeRegistry` | دالة |
| `ريديس_بيانات_ستروكتوريس_سيرياليزير_نوع_ريجيستري_جلب` | `redis_data_structures.serializer.TypeRegistry.get` | دالة |
| `ريديس_بيانات_ستروكتوريس_سيرياليزير_نوع_ريجيستري_ريجيستير` | `redis_data_structures.serializer.TypeRegistry.register` | دالة |
| `ريديس_بيانات_ستروكتوريس_ضبط_ضبط` | `redis_data_structures.set.Set` | دالة |
| `ريديس_بيانات_ستروكتوريس_ضبط_ضبط_أضف` | `redis_data_structures.set.Set.add` | دالة |
| `ريديس_بيانات_ستروكتوريس_ضبط_ضبط_احذف` | `redis_data_structures.set.Set.remove` | دالة |
| `ريديس_بيانات_ستروكتوريس_ضبط_ضبط_اسحب` | `redis_data_structures.set.Set.pop` | دالة |
| `ريديس_بيانات_ستروكتوريس_ضبط_ضبط_امسح` | `redis_data_structures.set.Set.clear` | دالة |
| `ريديس_بيانات_ستروكتوريس_ضبط_ضبط_حجم` | `redis_data_structures.set.Set.size` | دالة |
| `ريديس_بيانات_ستروكتوريس_ضبط_ضبط_ميمبيرس` | `redis_data_structures.set.Set.members` | دالة |
| `ريديس_بيانات_ستروكتوريس_ضبط_ضبط_يحتوي` | `redis_data_structures.set.Set.contains` | دالة |
| `ريديس_بيانات_ستروكتوريس_قاموس_قاموس` | `redis_data_structures.dict.Dict` | دالة |
| `ريديس_بيانات_ستروكتوريس_قاموس_قاموس_إلى_قاموس` | `redis_data_structures.dict.Dict.to_dict` | دالة |
| `ريديس_بيانات_ستروكتوريس_قاموس_قاموس_احذف` | `redis_data_structures.dict.Dict.delete` | دالة |
| `ريديس_بيانات_ستروكتوريس_قاموس_قاموس_امسح` | `redis_data_structures.dict.Dict.clear` | دالة |
| `ريديس_بيانات_ستروكتوريس_قاموس_قاموس_جلب` | `redis_data_structures.dict.Dict.get` | دالة |
| `ريديس_بيانات_ستروكتوريس_قاموس_قاموس_حجم` | `redis_data_structures.dict.Dict.size` | دالة |
| `ريديس_بيانات_ستروكتوريس_قاموس_قاموس_ضبط` | `redis_data_structures.dict.Dict.set` | دالة |
| `ريديس_بيانات_ستروكتوريس_قاموس_قاموس_عناصر` | `redis_data_structures.dict.Dict.items` | دالة |
| `ريديس_بيانات_ستروكتوريس_قاموس_قاموس_قيم` | `redis_data_structures.dict.Dict.values` | دالة |
| `ريديس_بيانات_ستروكتوريس_قاموس_قاموس_مفاتيح` | `redis_data_structures.dict.Dict.keys` | دالة |
| `ريديس_بيانات_ستروكتوريس_قاموس_قاموس_يكسيستس` | `redis_data_structures.dict.Dict.exists` | دالة |
| `ريديس_بيانات_ستروكتوريس_كونيكتيون_كونيكتيون_ماناجير` | `redis_data_structures.connection.ConnectionManager` | دالة |
| `ريديس_بيانات_ستروكتوريس_كونيكتيون_كونيكتيون_ماناجير_أغلق` | `redis_data_structures.connection.ConnectionManager.close` | دالة |
| `ريديس_بيانات_ستروكتوريس_كونيكتيون_كونيكتيون_ماناجير_بيبيلين` | `redis_data_structures.connection.ConnectionManager.pipeline` | دالة |
| `ريديس_بيانات_ستروكتوريس_كونيكتيون_كونيكتيون_ماناجير_هيلث_تشيك` | `redis_data_structures.connection.ConnectionManager.health_check` | دالة |
| `ريديس_بيانات_ستروكتوريس_كونيكتيون_كونيكتيون_ماناجير_يكسيكوت` | `redis_data_structures.connection.ConnectionManager.execute` | دالة |
| `ريديس_بيانات_ستروكتوريس_كويوي_كويوي` | `redis_data_structures.queue.Queue` | دالة |
| `ريديس_بيانات_ستروكتوريس_كويوي_كويوي_اسحب` | `redis_data_structures.queue.Queue.pop` | دالة |
| `ريديس_بيانات_ستروكتوريس_كويوي_كويوي_اطّلع` | `redis_data_structures.queue.Queue.peek` | دالة |
| `ريديس_بيانات_ستروكتوريس_كويوي_كويوي_امسح` | `redis_data_structures.queue.Queue.clear` | دالة |
| `ريديس_بيانات_ستروكتوريس_كويوي_كويوي_بوش` | `redis_data_structures.queue.Queue.push` | دالة |
| `ريديس_بيانات_ستروكتوريس_كويوي_كويوي_حجم` | `redis_data_structures.queue.Queue.size` | دالة |
| `ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق` | `redis_data_structures.hash_map.HashMap` | دالة |
| `ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_احذف` | `redis_data_structures.hash_map.HashMap.delete` | دالة |
| `ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_امسح` | `redis_data_structures.hash_map.HashMap.clear` | دالة |
| `ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_جلب` | `redis_data_structures.hash_map.HashMap.get` | دالة |
| `ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_جلب_كل` | `redis_data_structures.hash_map.HashMap.get_all` | دالة |
| `ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_جلب_مفاتيح` | `redis_data_structures.hash_map.HashMap.get_keys` | دالة |
| `ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_حجم` | `redis_data_structures.hash_map.HashMap.size` | دالة |
| `ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_ضبط` | `redis_data_structures.hash_map.HashMap.set` | دالة |
| `ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_عناصر` | `redis_data_structures.hash_map.HashMap.items` | دالة |
| `ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_قيم` | `redis_data_structures.hash_map.HashMap.values` | دالة |
| `ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_مفاتيح` | `redis_data_structures.hash_map.HashMap.keys` | دالة |
| `ريديس_بيانات_ستروكتوريس_هاش_طبّق_هاش_طبّق_يكسيستس` | `redis_data_structures.hash_map.HashMap.exists` | دالة |
| `ريديس_بيانات_ستروكتوريس_هيلث_تشيك_ريديس_كونيكتيون` | `redis_data_structures.health.check_redis_connection` | دالة |
| `ريديس_بيانات_ستروكتوريس_هيلث_جلب_ريديس_ميتريكس` | `redis_data_structures.health.get_redis_metrics` | دالة |
| `ريديس_بيانات_ستروكتوريس_يكسيبتيونس_ريديس_بيانات_ستروكتور_خطأ` | `redis_data_structures.exceptions.RedisDataStructureError` | دالة |
| `ريديس_بيانات_ستروكتوريس_يكسيبتيونس_ريديس_كونيكتيون_خطأ` | `redis_data_structures.exceptions.RedisConnectionError` | دالة |
| `ريديس_بيانات_ستروكتوريس_يكسيبتيونس_سيركويت_بريكير_خطأ` | `redis_data_structures.exceptions.CircuitBreakerError` | دالة |
| `ريديس_بيانات_ستروكتوريس_يكسيبتيونس_سيرياليزاتيون_خطأ` | `redis_data_structures.exceptions.SerializationError` | دالة |
| `ريديس_بيانات_ستروكتوريس_يكسيبتيونس_فاليداتيون_خطأ` | `redis_data_structures.exceptions.ValidationError` | دالة |
| `ريديس_بيانات_ستروكتوريس_يكسيبتيونس_كاباسيتي_خطأ` | `redis_data_structures.exceptions.CapacityError` | دالة |
| `ريديس_بيانات_ستروكتوريس_يكسيبتيونس_كونفيجوراتيون_خطأ` | `redis_data_structures.exceptions.ConfigurationError` | دالة |
| `ريديس_بيانات_ستروكتوريس_يكسيبتيونس_مهلة_خطأ` | `redis_data_structures.exceptions.TimeoutError` | دالة |
| `ريديس_بيانات_ستروكتوريس_يكسيبتيونس_نوع_ريجيستري_خطأ` | `redis_data_structures.exceptions.TypeRegistryError` | دالة |
| `ريديس_بيانات_ستروكتوريس_يكسيبتيونس_وبيراتيون_خطأ` | `redis_data_structures.exceptions.OperationError` | دالة |
| `ريديس_بيانات_ستروكتوريس_أساس_بيدانتيك_افيلابل` | `redis_data_structures.base.PYDANTIC_AVAILABLE` | ثابت |
| `ريديس_بيانات_ستروكتوريس_سيرياليزير_بيدانتيك_افيلابل` | `redis_data_structures.serializer.PYDANTIC_AVAILABLE` | ثابت |
| `ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير_كومبريسيون_ماركير` | `redis_data_structures.serializer.Serializer.COMPRESSION_MARKER` | ثابت |
| `ريديس_بيانات_ستروكتوريس_سيرياليزير_سيرياليزير_كومبريسيون_ماركير_LEN` | `redis_data_structures.serializer.Serializer.COMPRESSION_MARKER_LEN` | ثابت |
