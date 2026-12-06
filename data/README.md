# Benchmark 数据集

各任务的固定划分位于仓库根目录的 `data/<任务名>/`。目录名与 `benchmark/` 下的任务名一致。每个目录包含 `train.csv`、`test.csv`、`split.json` 和验证集文件。`Youtube_Collusion_Scam` 的验证集文件名为 `validation.csv`，其余任务使用 `valid.csv`。

`benchmark/` 和 `single_agent/` 的训练、评估和绘图共用这里的数据。多个工作目录也可以通过 `RESCO_DATA_ROOT` 指向同一份数据根目录。PowerShell 示例：

```powershell
$env:RESCO_DATA_ROOT = 'D:\ResCo_LF\data'
python benchmark/run.py --dataset AGnews --no-distiller
python single_agent/AGnews/orchestrator.py --version v1 --iterations 0
```

结果中的 `input_sha256` 以 `data/<文件名>` 标识当前任务的共享数据文件，实际文件位于 `data/<任务名>/` 或 `RESCO_DATA_ROOT/<任务名>/`。
