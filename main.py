import argparse
import os
import sys
import asyncio
from pathlib import Path
from mmengine import DictAction

root = str(Path(__file__).resolve().parents[0])
sys.path.append(root)

from src.logger import logger
from src.config import config
from src.models import model_manager
from src.agent import create_agent

def parse_args():
    parser = argparse.ArgumentParser(description='main')
    parser.add_argument("--config", default=os.path.join(root, "configs", "config_main.py"), help="config file path")

    parser.add_argument(
        '--cfg-options',
        nargs='+',
        action=DictAction,
        help='override some settings in the used config, the key-value pair '
        'in xxx=yyy format will be merged into config file. If the value to '
        'be overwritten is a list, it should be like key="[a,b]" or key=a,b '
        'It also allows nested list/tuple values, e.g. key="[(a,b),(c,d)]" '
        'Note that the quotation marks are necessary and that no white space '
        'is allowed.')
    args = parser.parse_args()
    return args


async def main():
    # Parse command line arguments
    args = parse_args()

    # Initialize the configuration
    config.init_config(args.config, args)

    # Initialize the logger
    logger.init_logger(log_path=config.log_path)
    logger.info(f"| Logger initialized at: {config.log_path}")
    logger.info(f"| Config:\n{config.pretty_text}")

    # Registed models
    model_manager.init_models(use_local_proxy=False)
    logger.info("| Registed models: %s", ", ".join(model_manager.registed_models.keys()))

    # Create agent
    print("config", config)
    agent = await create_agent(config)
    logger.visualize_agent_tree(agent)

    # Run example
    task = '''你是一位专业的微服务系统运维专家和故障诊断分析师。你需要运用系统性的分析方法来识别和解决微服务架构中的故障问题。

**任务说明**
请基于提供的故障描述和相关数据，进行全面的根因分析。你需要：
1. 仔细阅读故障现象描述
2. 分析提供的监控数据、日志文件等证据
3. 运用适当的故障诊断方法（如5Why分析、故障树分析等）
4. 提供清晰的推理过程和证据链


After completing your analysis, you MUST provide your final conclusion in the following JSON format:

```json
{
    "affected_service": "specific service name that experienced the issue",
    "root_cause": "detailed root cause analysis with supporting evidence",
    "solution": "specific resolution steps and recommendations"
}
```

**Analysis Process**

1. **Information Gathering**: Use available tools to collect logs, metrics, and system data
2. **Problem Analysis**: Apply RCA methodologies (5-Why, Fishbone, Fault Tree, etc.)
3. **Root Cause Identification**: Identify the primary cause based on evidence
4. **Solution Recommendation**: Provide actionable remediation steps
5. **Final Output**: Present findings in the required JSON format

**Important Notes**

- The "affected_service" field should contain the exact service name that experienced the issue
- The "root_cause" field should provide a comprehensive root cause analysis with supporting evidence
- The "solution" field should include specific, actionable steps to resolve the issue and prevent recurrence
- Always base your conclusions on concrete evidence from logs, metrics, or system data
- If multiple services are affected, identify the primary service that triggered the cascade failure
            

你可以访问的目录是: `/Users/haorantang/Project/RCAgentEval/data/eval-data/data1`, 这里存储了所有的观测数据。
- conclusion.parquet中包含了可能存在异常的一些http请求，列名如下：SpanName, Issues, AbnormalAvgDuration, NormalAvgDuration, AbnormalSuccRate, NormalSuccRate, AbnormalP90, NormalP90, AbnormalP95, NormalP95, AbnormalP99, NormalP99.
- abnormal_traces.parquet和normal_traces.parquet中包含了出现异常期间和正常期间的trace信息，通过span_id和parent_span_id可以构建span树，列名如下：time, trace_id, span_id, parent_span_id, span_name, attr.span_kind, service_name, duration, attr.status_code, attr.k8s.pod.name, attr.k8s.service.name, attr.k8s.namespace.name.
- abnormal_logs.parquet和normal_logs.parquet中包含了出现异常期间和正常期间的log信息，列名如下：time, trace_id, span_id, level, service_name, message, attr.k8s.pod.name, attr.k8s.service.name, attr.k8s.namespace.name.


请开始你的分析：


'''
    res = await agent.run(task)
    logger.info(f"| Result: {res}")

if __name__ == '__main__':
    asyncio.run(main())