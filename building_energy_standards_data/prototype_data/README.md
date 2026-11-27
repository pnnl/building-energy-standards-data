# DOE commercial prototype data

Data the DOE commercial prototype models (PNNL) are built with that is not a code table, kept
beside the code tables it refers to. These files are not database tables: `setup_database.py`
does not load them, and nothing in this package reads them.

## `doe_prototype_ventilation.json`

The outdoor-air requirement of each prototype zone type, for the two ventilation tables the
prototypes use: `62_1_1999` (codes before 62.1-2004) and `62_1_2004` (62.1-2004 and every later
code). Each space type is, per table, one of:

- `row`: a row of `database_files/level_3_ventilation_62_1_<year>.json` (table, primary and
  secondary space type) whose rates the prototype uses, with `occupancy_ft2_per_person` where the
  prototype's occupancy is not the row's;
- `values`: the prototype's own rates where no 62.1 row has them, with their `source` (exhaust-
  driven kitchens, air-change-based hospital rooms, apartments, spaces with no outdoor air);
- `blend`: an area-weighted mix of other entries (the large and medium office blends), from the
  components' 62.1-2004 values.

Units are IP: cfm/person, cfm/ft2, ft2/person. The prototype workflow builds its SI tables from
this file and the 62.1 tables it references (`_tools/oa_from_besd.py` in the prototype
repository); the source was PNNL's `90.1_IECC_ventilation_and_DCV_requirements.xlsx`.
