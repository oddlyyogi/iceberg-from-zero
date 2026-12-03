from quality import problems


def publish(table, batch, tag):
    main = table.current_snapshot().snapshot_id
    table.manage_snapshots().create_branch(main, "audit").commit()
    table.append(batch, branch="audit")
    audit = table.snapshot_by_name("audit").snapshot_id
    found = problems(table.scan(snapshot_id=audit).to_arrow())
    ok = not any(found.values())
    ops = table.manage_snapshots()
    if ok:
        ops.set_current_snapshot(snapshot_id=audit).create_tag(audit, tag)
    ops.remove_branch("audit").commit()
    return ok, found
