RAG_KB = """
    CREATE TABLE `knowledge1_project` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `status` smallint(5) unsigned NOT NULL,
  `comment` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=62 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
    
    CREATE TABLE `knowledge1_base` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `category` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `status` smallint(5) unsigned NOT NULL,
  `comment` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `embedding_id` bigint(20) NOT NULL,
  `project_id` bigint(20) NOT NULL,
  `group_name` varchar(100) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `knowledge1_base_embedding_id_5a2b3d0c_fk_knowledge1_config_id` (`embedding_id`),
  KEY `knowledge1_base_project_id_368dd748_fk_knowledge1_project_id` (`project_id`),
  CONSTRAINT `knowledge1_base_embedding_id_5a2b3d0c_fk_knowledge1_config_id` FOREIGN KEY (`embedding_id`) REFERENCES `knowledge1_config` (`id`),
  CONSTRAINT `knowledge1_base_project_id_368dd748_fk_knowledge1_project_id` FOREIGN KEY (`project_id`) REFERENCES `knowledge1_project` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=169 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
"""
