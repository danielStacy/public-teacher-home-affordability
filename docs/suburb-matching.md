# Suburb matching

How Valuer-General localities (sales data) are matched to Census suburbs (Suburbs and Localities, SAL), and which are in Greater Melbourne. The code is in `src/affordability/geography.py`, and the results are in `data/processed/suburbs.parquet`.

## Rules

Each locality is matched to at most one Census suburb, in this order:

1. **Manual:** an entry in `MANUAL_MATCHES` in `geography.py`.
2. **Council:** the locality has a council in brackets, as in `ASCOT (GREATER BENDIGO)`, and one Census suburb has the same name and council, as in `Ascot (Greater Bendigo - Vic.)`.
3. **Name:** exactly one Victorian Census suburb has the locality's name, ignoring case and the Census qualifier `(Vic.)`.

Anything else is left unmatched and out of the matching analysis.

**Greater Melbourne** is the ABS Greater Capital City Statistical Area (code `2GMEL`). A Census suburb straddling the boundary counts as Melbourne if more than half of its area is inside.

## Results (2026-12-16)

- 799 of 803 localities matched: 763 by name, 29 by hand and 7 by council.
- 460 matched localities are in Greater Melbourne.
- 4 are unmatched (listed below).

## Boundary suburbs

Seven Census suburbs straddle the Greater Melbourne boundary. Each percentage is the share of the suburb's area inside Greater Melbourne. Only Lang Lang and Longwarry appear in the sales data.

Counted as Melbourne:

- Heath Hill: 64%
- Lang Lang: 65% (in the sales data)

Not counted as Melbourne:

- Little River (Vic.): 37%
- Longwarry: 18% (in the sales data)
- Modella: 35%
- Nyora (Vic.): 12%
- Parwan: 34%

## Matched by hand

The 29 manual matches are in `MANUAL_MATCHES` in `src/affordability/geography.py`. Each entry's comment names the Census suburb and, where useful, the evidence. All were checked on a map.

- **Name suggests a Melbourne suburb (11):** for example ALTONA EAST to Altona (Vic.).
- **Name suggests a regional suburb (5):** for example LARA LAKE to Lara. These are outside Greater Melbourne, so they do not change the Melbourne results.
- **No suggestion from the name (13):** placed using maps, place histories and street addresses. For example, BALCOMBE and OSBORNE (the 1850s Osborne township, now home to Osborne Primary School and Osborne Drive) are both in Mount Martha.

Weaker matches, flagged in the code comments: PATTERSON GARDENS (house prices are close to Patterson Lakes', but the estate itself is not yet confirmed), WESTGARTH (the name is also used for part of Fitzroy North), and STUDFIELD and FIVEWAYS (each touches a neighbouring suburb).

## Unmatched localities (4)

These are left out of the matching analysis.

- **FISHERMANS BEND** (units): a renewal area spanning Port Melbourne, South Melbourne and Docklands. Its unit sales cannot be placed in one Census suburb, and its median is well above Port Melbourne's.
- **GREEN LAKE** (houses): two Victorian places share the name. Its prices are regional, so it is unlikely to affect the Melbourne results.
- **SYNDAL** (houses and units): straddles Mount Waverley and Glen Waverley.
- **HILLSIDE (GREATER MELBOURNE)** (houses): "Greater Melbourne" is not a council. The Melbourne Hillside is Hillside (Melton - Vic.), `SAL21193`, but the separate locality `HILLSIDE (MELTON)` already matches it.

## Localities sharing a Census suburb

In Greater Melbourne, 19 Census suburbs each take two or three sales series. For example, MOUNT MARTHA, BALCOMBE and OSBORNE all sit in Mount Martha.

Each locality stays a separate row with its own published prices and takes the household income of the Census suburb that contains it. Medians are never combined, because a median of medians is not a median. See the 2026-12-16 entry in `docs/decisions.md`.

**Limitations:** the income describes the whole Census suburb, not the sub-locality. These suburbs also count more than once in citywide summaries.

## Adding a manual match

1. Find the Census suburb that contains the locality, using a map. The Census suburb codes and names are in `data/processed/census_suburbs.parquet`.
2. Add an entry to `MANUAL_MATCHES` in `src/affordability/geography.py`, with the locality spelled exactly as listed above:

   ```python
   MANUAL_MATCHES: dict[str, str] = {
       "KEW NORTH": "SAL21336",  # Kew (Vic.); checked on a map
   }
   ```

3. Run `uv run pytest`. A test checks that every code in `MANUAL_MATCHES` exists.
4. Rebuild with `uv run python -m affordability.build`.

If the Census suburb already has its own sales series (Kew, for Kew North), the new locality shares its income. See "Localities sharing a Census suburb".
