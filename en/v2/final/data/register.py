"""The member register, in an Excel spreadsheet."""
import re
import zipfile
from datetime import date, datetime, timedelta

import numpy as np
from openpyxl import Workbook

from world import RAW, MEMBERS, REREGISTERED, PLANTS, rng


NOMES = ["Maria", "José", "Ana", "João", "Antônio",
         "Francisca", "Carlos", "Luzia", "Paulo", "Conceição",
         "Pedro", "Sebastião", "Raimunda", "Lúcia", "Benedito",
         "Márcia", "Geraldo", "Aparecida", "Osvaldo", "Tereza",
         "Rogério", "Cláudia", "Edson", "Simone", "Valdir",
         "Débora", "Wanderley", "Iracema", "Divino", "Lázara"]
SOBRENOMES = ["Silva", "Souza", "Oliveira", "Pereira",
              "Lima", "Ferreira", "Costa", "Rodrigues",
              "Alves", "Gomes", "Ribeiro", "Martins", "Araújo",
              "Barbosa", "Rocha", "Mendonça", "Batista",
              "Conceição", "Magalhães", "Assunção", "Brandão",
              "Guimarães", "Simões", "Falcão", "Gonçalves"]
BUSINESSES = ["Bakery", "Inn", "Auto shop", "Grocery",
              "Restaurant", "Pharmacy", "Butcher",
              "Ice cream shop"]
KINDS = ["residential", "commercial", "rural"]


def id_digits(first):
    # nine drawn digits and the two check digits
    d = [first] + [int(x) for x in rng.integers(0, 10, 8)]
    for n in (9, 10):
        total = sum(v * (n + 1 - i) for i, v in enumerate(d))
        d.append(total * 10 % 11 % 10)
    return "".join(str(v) for v in d)


def dashed(member_id):
    return (f"{member_id[:3]}.{member_id[3:6]}."
            f"{member_id[6:9]}-{member_id[9:]}")


def build_register():
    people = []
    for plant, n in MEMBERS.items():
        for _ in range(n):
            kind = rng.choice(KINDS, p=[0.72, 0.18, 0.10])
            name = (f"{rng.choice(NOMES)} "
                    f"{rng.choice(SOBRENOMES)} "
                    f"{rng.choice(SOBRENOMES)}")
            weight = {"residential": rng.uniform(0.6, 1.4),
                      "commercial": rng.uniform(2.5, 6.0),
                      "rural": rng.uniform(1.8, 4.0)}[kind]
            people.append({"plant": plant, "kind": str(kind),
                           "name": name, "weight": weight})
    rng.shuffle(people)
    used = set()
    for p in people:
        while True:
            member_id = id_digits(int(rng.integers(0, 10)))
            if member_id not in used:
                used.add(member_id)
                p["member_id"] = member_id
                break
    # Dirceu from the bakery and the other Dirceu, from Pojoaque
    dirceu = next(p for p in people
                  if p["plant"] == "tesuque"
                  and p["kind"] == "commercial"
                  and p["member_id"][0] == "0")
    dirceu.update(name="Dirceu Alves", weight=5.6,
                  business="Plaza Bakery")
    other = next(p for p in people
                 if p["plant"] == "pojoaque"
                 and p["kind"] == "residential")
    other["name"] = "Dirceu Alves"
    for p in people:
        if p["kind"] == "commercial" and "business" not in p:
            p["business"] = (f"{rng.choice(BUSINESSES)} "
                             f"{p['name'].split()[1]}")
    # shares in percent with 4 places, 100% per plant
    for plant in PLANTS:
        group = [p for p in people if p["plant"] == plant]
        weights = np.array([p["weight"] for p in group])
        pct = np.round(weights / weights.sum() * 100, 4)
        pct[-1] = round(100 - pct[:-1].sum(), 4)
        for p, c in zip(group, pct):
            p["share"] = float(c)
    # the 39 of the reregistration: ID starting with zero, in Tesuque
    candidates = [p for p in people
                  if p["plant"] == "tesuque"
                  and p["member_id"][0] == "0" and p is not dirceu]
    chosen = [dirceu] + list(
        rng.choice(candidates, REREGISTERED - 1, replace=False))
    for p in chosen:
        p["reregistered"] = True
    # fine adjustment: the shares that close the story to the cent
    second = next(p for p in people if p.get("reregistered")
                  and p is not dirceu)
    largest = max((p for p in people
                   if p["plant"] == "tesuque"
                   and not p.get("reregistered")),
                  key=lambda p: p["share"])
    for p, new in [(dirceu, 1.3954), (second, 0.1181)]:
        leftover = p["share"] - new
        largest["share"] = round(largest["share"] + leftover, 4)
        p["share"] = new
    return people, dirceu


def write_register(people):
    wb = Workbook()
    ws = wb.active
    ws.title = "Members"
    ws.append(["Code", "Name", "Member ID", "Type", "Plant",
               "Share (%)", "Average usage (kWh)", "Status",
               "Updated on"])
    plant_name = {"espanola": "Española",
                  "pojoaque": "Pojoaque",
                  "tesuque": "Tesuque"}
    new_ones = []
    for code, p in enumerate(people, start=1001):
        way = rng.random()
        if way < 0.70:
            member_id = dashed(p["member_id"])
        elif way < 0.85:
            member_id = p["member_id"]
        elif way < 0.95:
            member_id = f"{p['member_id'][:9]}-{p['member_id'][9:]}"
        else:
            member_id = f" {dashed(p['member_id'])} "
        usage = p["usage"] if rng.random() > 0.04 else 0
        status = ("Inactive" if p.get("reregistered")
                  else "Active")
        ws.append([code, p["name"], member_id, p["kind"],
                   plant_name[p["plant"]], p["share"], usage,
                   status, date(2023, 1, 1) + timedelta(
                       days=int(rng.integers(0, 1400)))])
        if p.get("reregistered"):
            new_ones.append(p)
    first = 1001 + len(people)
    for code, p in enumerate(new_ones, start=first):
        ws.append([code, p["name"], int(p["member_id"]), p["kind"],
                   plant_name[p["plant"]], p["share"],
                   p["usage"], "Active",
                   date(2027, 2, 1)
                   + timedelta(days=int(rng.integers(0, 6)))])
    wb.properties.creator = "Sunshare"
    wb.properties.created = datetime(2027, 3, 1, 8, 0)
    file = RAW / "member_register.xlsx"
    wb.save(file)
    freeze_zip(file)


def freeze_zip(file):
    # rewrites the .xlsx with fixed dates: the same bytes every run
    with zipfile.ZipFile(file) as z:
        parts = [(i.filename, z.read(i))
                 for i in z.infolist()]
    with zipfile.ZipFile(file, "w",
                         zipfile.ZIP_DEFLATED) as z:
        for name, data in parts:
            if name == "docProps/core.xml":  # write time
                data = re.sub(rb"(modified[^>]*>)[^<]+",
                              rb"\g<1>2027-03-01T08:00:00Z",
                              data)
            info = zipfile.ZipInfo(name, (2027, 3, 1, 8, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, data)
