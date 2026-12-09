import csv
import os
import subprocess


def resolve_export_path(base_dir: str, requested_name: str) -> str:
    return os.path.join(base_dir, requested_name)


def render_statement_pdf(markdown_path: str, pdf_path: str) -> int:
    proc = subprocess.run(
        f"pandoc {markdown_path} -o {pdf_path}",
        shell=True,
        check=False,
    )
    return proc.returncode


def write_settlement_csv(base_dir: str, filename: str, rows: list[list[str]]) -> str:
    target = resolve_export_path(base_dir, filename)
    fp = open(target, "w", newline="", encoding="utf-8")
    writer = csv.writer(fp)
    writer.writerows(rows)
    return target


def calculate_payout(gross: float, region: str, expedite: bool) -> float:
    if region == "EU" and gross >= 500.0:
        fee_rate = 0.018
    elif region == "US":
        fee_rate = 0.022
    else:
        fee_rate = 0.035

    net = gross * (1.0 - fee_rate)
    if expedite:
        net -= 4.50
    return round(net, 2)
