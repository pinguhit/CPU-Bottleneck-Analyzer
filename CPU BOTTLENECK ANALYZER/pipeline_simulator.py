from cycle_model import get_latency

def simulate_pipeline(instructions):
    reg_ready = {}
    current_cycle = 0

    timeline = []

    raw_stalls = 0
    mem_stalls = 0
    branch_penalty = 0  # will stay 0 now

    war_count = 0
    waw_count = 0

    last_reads = {}
    last_writes = {}

    memory_ready_time = 0

    for i, inst in enumerate(instructions):
        opcode = inst["opcode"]
        dest = inst["dest"]
        srcs = [s for s in inst["src"] if s]

        latency = get_latency(opcode)

        # -------------------------
        # Register readiness
        # -------------------------
        reg_ready_time = current_cycle
        for src in srcs:
            if src in reg_ready:
                reg_ready_time = max(reg_ready_time, reg_ready[src])

        # -------------------------
        # Memory readiness
        # -------------------------
        mem_ready_time = current_cycle
        if opcode in ["LOAD", "STORE"]:
            mem_ready_time = memory_ready_time

        # -------------------------
        # Final ready time
        # -------------------------
        ready_time = max(current_cycle, reg_ready_time, mem_ready_time)

        # -------------------------
        # Stall tracking
        # -------------------------
        reg_wait = max(0, reg_ready_time - current_cycle)
        mem_wait = max(0, mem_ready_time - current_cycle)

        raw_stalls += reg_wait
        mem_stalls += mem_wait

        stall = max(0, ready_time - current_cycle)

        issue_time = ready_time
        complete_time = issue_time + latency

        # -------------------------
        # Memory update
        # -------------------------
        if opcode in ["LOAD", "STORE"]:
            memory_ready_time = complete_time

        # -------------------------
        # WAR hazard
        # -------------------------
        for src in srcs:
            if src in last_reads and dest == src:
                war_count += 1

        # -------------------------
        # WAW hazard
        # -------------------------
        if dest in last_writes:
            waw_count += 1

        # -------------------------
        # Update tracking
        # -------------------------
        for src in srcs:
            last_reads[src] = i

        if dest:
            last_writes[dest] = i
            reg_ready[dest] = complete_time

        timeline.append({
            "inst": inst,
            "issue": issue_time,
            "complete": complete_time,
            "stall": stall
        })

        current_cycle = issue_time + 1

    total_cycles = max(t["complete"] for t in timeline) if timeline else 0

    return {
        "timeline": timeline,
        "total_cycles": total_cycles,
        "raw_stalls": raw_stalls,
        "mem_stalls": mem_stalls,
        "branch_penalty": 0,  # always 0 now
        "war_count": war_count,
        "waw_count": waw_count
    }