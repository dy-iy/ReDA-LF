# v3 → v4

本轮决策：修改 LF。本轮针对低覆盖问题，优先扩展已有高影响 LF 的安全覆盖，同时修补若干明显误标上下文。重点补充数字评分、常见喜爱/推荐表达、sucks/bored/dull/mess 等负面判决、waste/don't bother/regret 等劝退表达，以及 classic/masterpiece/one of the best ever 等正向总评；并对 could/might have been a good movie、not a masterpiece、not worth the wait 等常见反例加保护，降低简单投票冲突和假阳性。

| 操作 | LF | 原因 |
| --- | --- | --- |
| 修改 | `lf_negative_waste` | 扩展 waste of a movie、you'll waste time/money、don't bother、save yourself the time、not worth the wait、want my money back、regret watching/renting 等高频劝退信号，覆盖现有 waste 规则遗漏的负面结尾。 |
| 修改 | `lf_negative_direct_verdict` | 补充 sucks/sucked、was bored、bored to tears、dull/tedious movie、complete mess/disaster/failure、painful to watch 等直接负面总评，并防止 sucks you in、never boring 等正向语境误触发。 |
| 修改 | `lf_positive_direct_verdict` | 将 masterpieces/classic/gem、one of the best films、the best movie I've ever seen、top films of all time、this film is my favorite 等强烈正向总评纳入判决，并用 not a masterpiece、not the best 等守卫避免反向误报。 |
| 修改 | `lf_positive_personal_enjoyment` | 扩展现在时喜爱表达，如 i love/like/enjoy this movie、I'm a fan、I found it entertaining、I had a good time、fun to watch、kept me entertained，同时保护 didn't love、not a fan、not fun to watch 等否定。 |
| 修改 | `lf_positive_good_film_phrase` | 该规则覆盖较高但准确率偏低，常把 could/might have been a good movie 或否定/反问语境误判为正面；本轮加入假设和否定保护，并扩展到 great family film、good thriller、solid/funny film 等常见正面表达。 |
