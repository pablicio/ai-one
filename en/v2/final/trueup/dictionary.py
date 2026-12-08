"""Data dictionary: what is known about each raw source."""

SOURCES = {
    "espanola": {
        "file": "inverters/espanola/espanola_YYYY-MM.csv",
        "format": "Latin-1; ';'; title row; '1.234,5'",
        "unit": "Wh (kWh from 9 to 11/2/2027)",
        "time": "local, no timezone",
        "columns": ["Date", "Time", "Inverter", "Energy"]},
    "pojoaque": {
        "file": "inverters/pojoaque/YYYY-MM-DD.json",
        "format": "JSON from the API, one file per day",
        "unit": "kWh",
        "time": "local until 2/11/2027; UTC ('Z') after",
        "columns": ["inverter", "start", "energy_kwh"]},
    "tesuque": {
        "file": "inverters/tesuque/"
                   "tesuque_YYYY-MM.csv",
        "format": "UTF-8 with BOM; ','; decimal point",
        "unit": "kWh",
        "time": "local, no timezone",
        "columns": ["timestamp", "inverter", "energy_kwh"]},
    "register": {
        "file": "member_register.xlsx",
        "format": "Excel; member ID as text, with or without dashes",
        "unit": "share in %; usage in kWh/month",
        "time": "-",
        "columns": ["Code", "Name", "Member ID", "Type", "Plant",
                    "Share (%)", "Average usage (kWh)",
                    "Status", "Updated on"]},
}
