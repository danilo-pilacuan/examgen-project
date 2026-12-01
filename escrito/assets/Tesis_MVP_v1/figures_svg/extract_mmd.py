import re
from pathlib import Path

src = Path("docs/graphs.md").read_text(encoding="utf-8")
out = Path("escrito/assets/Tesis_MVP_v1/figures_svg")
out.mkdir(parents=True, exist_ok=True)

# (start_line_1based, name) for each mermaid block needed by the thesis
targets = [
    (23,  "g00_level_1_system_context"),
    (45,  "g01_level_2_deployment_and_containers"),
    (80,  "g02_3_1_conversational_context"),
    (114, "g03_3_1_1_tool_capability_map"),
    (191, "g05_3_2_exam_generation_pipeline_invoked_from_the_chat"),
    (254, "g07_level_4_primary_graph_agent_harnessing"),
    (297, "g08_4_1_agent_harness_planes"),
    (356, "g09_4_1_1_runtime_layer_components"),
    (374, "g10_4_1_2_context_and_state_layer_components"),
    (405, "g11_4_1_3_tools_layer_complete_capability_graph"),
    (465, "g12_4_1_4_tool_layer_guardrails_services_and_outputs"),
    (499, "g13_4_1_5_policy_and_safety_layer_components"),
    (521, "g14_4_1_6_observability_and_evaluation_layer_components"),
    (545, "g15_4_1_7_ux_and_transport_layer_components"),
    (573, "g22_evaluation_harness_sublayers"),
    (745, "g23_4_2_harness_control_loop_and_evidence_checkpoints"),
    (783, "g24_harness_execution_flow"),
    (805, "g25_runtime_flow_exam_generation_in_the_chat"),
]

lines = src.splitlines()
for start, name in targets:
    # line `start` (1-based) is the ```mermaid fence; diagram starts next line
    assert lines[start - 1].strip() == "```mermaid", f"{name}: fence mismatch at {start}: {lines[start-1]!r}"
    body = []
    i = start  # 0-based index of first diagram line
    while i < len(lines) and lines[i].strip() != "```":
        body.append(lines[i])
        i += 1
    assert i < len(lines), f"{name}: closing fence not found"
    (out / f"{name}.mmd").write_text("\n".join(body) + "\n", encoding="utf-8")
    print(f"{name}: {len(body)} lines")
