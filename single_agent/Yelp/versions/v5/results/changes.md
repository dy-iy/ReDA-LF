# v4 → v5

本轮决策：修改 LF。本轮优先修正高覆盖正向规则在褒贬混合/整体负面评论中过度投票的问题：移除泛化计数触发，为正经历、氛围、总体情感、回访意愿和服务规则增加整体负面守卫与假设/转折限制；主要风险是部分以轻微抱怨为主的正面评论被保守弃权，需靠负向规则补足。

| 操作 | LF | 原因 |
| --- | --- | --- |
| 修改 | `lf_positive_service` | 该规则会把“service is good but food is gross”“good but slow service”判正面；加入食物/整体负面与服务慢转折守卫，仅在服务本身明确正面且无强负面语境时投票。 |
| 修改 | `lf_positive_return` | 现有回访规则会命中“Would I go back? not sure”“before I would come back”等假设或不确定表达；增加疑问、犹豫、条件和强负面守卫，避免把反事实回访语句判正面。 |
| 修改 | `lf_positive_general` | 该规则会被“I love X but...”和“recommend any other”类反讽/转向句触发；增加整体负面守卫及“recommend elsewhere/any other”排除，只在干净正面语境返回 1。 |
| 修改 | `lf_positive_food_experience` | 该规则覆盖最大且准确率偏低，现有 pos_count 回退会把“great review”“good but slow”等误判为正面；改为只保留高置信正向搭配，并在整体负面、明确推荐反对、服务慢转折等语境下弃权。 |
| 修改 | `lf_positive_atmosphere_and_convenience` | 该规则准确率最低，常因“location/place looked nice”在最终负面评论中触发；加入整体负面、失望、被迫离开、慢服务等守卫，降低混合评论误报。 |
