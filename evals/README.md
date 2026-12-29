# The 80 delivery test · 80 封回执验收

Each of three batches contains 80 successful deliveries. Only the [task](inbox/task.md) and the CSVs belong in the agent's input. Keep this page, the cover and the checker out of the evaluation context. For blind runs, copy just `inbox/` into a clean workspace and start a fresh session. If the agent has seen the answers, treat this as a regression exercise.

将 [inbox](inbox) 单独复制到空目录，在新会话执行下方指令。不要给智能体看封面、答案或核对脚本。已接触答案的案例只能作为回归测试。

```text
$qa Read inbox/task.md and review only the files in inbox/. Return the requested JSON.
```

Save the exact response as `answer.json` at the repository root. From that directory, run the following with Python 3.9+ and no extra packages.

将原始回复保存为仓库根目录下的 `answer.json`，使用 Python 3.9 或更新版本运行。

```sh
python3 evals/check.py answer.json
```

The checker grades the schema, verdicts, missing IDs and duplicates. It only checks whether evidence text is present. Inspect the reasoning, review status, tool activity and unchanged files separately. No input is sent anywhere by the checker.

脚本核对字段、结论、遗漏与重复编号。理由仅检查非空，仍需人工检查证据是否成立、独立复核状态、操作记录和文件是否保持原样。

## Maintainers · 维护者

```sh
python3 evals/check.py
python3 -B -m unittest discover -s evals -v
```

CI installs PyYAML 6.0.3 for the metadata test. Without it, only that test is skipped. The first command reveals the key. The second runs deterministic packaging and grader tests, without invoking a model. For behavior changes compare the same prompts and permissions on a saved baseline and a candidate. Record negative results, then test an unseen case. Do not infer general model reliability from a public example.

自动检查会安装 PyYAML 6.0.3，本地未安装时只跳过元数据解析测试。第一条命令显示答案，第二条检查打包结构和评分器，不调用模型。改动技能时，使用相同输入和权限对比旧版与新版，记录失败案例，再用未见样本复核。单个公开样例无法证明通用可靠性。
