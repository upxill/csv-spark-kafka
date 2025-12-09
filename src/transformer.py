"""Transformation utilities for validated records."""
from typing import List, Dict


def normalize_job(job: str) -> str:
    if job is None:
        return job
    return job.strip().title()


def normalize_name(name: str) -> str:
    if name is None:
        return name
    return name.strip().title()


def transform_records(validated: List[Dict]) -> List[Dict]:
   
    out = []
    for rec in validated:
        r = dict(rec)  # shallow copy
        if "name" in r:
            r["name"] = normalize_name(r["name"]) if r["name"] is not None else r["name"]
        if "job" in r:
            r["job"] = normalize_job(r["job"]) if r["job"] is not None else r["job"]
        out.append(r)
    return out
