# Grammalecte dictionary generator

This package creates a json dictionnary for [Grammalecte](https://www.grammalecte.net/) from a human-readable csv file.

## Usage

```
$ dgen --help
usage: dictionary-generator [-h] [--grammalecte-dir GRAMMALECTE_DIR] input [output]

Generate a Grammalecte usable JSON dictionary from TSV file.

positional arguments:
  input                 Path to the TSV file.
  output                Path to the custom JSON file created Default is "./custom_dict.json"

options:
  -h, --help            show this help message and exit
  --grammalecte-dir, -gd GRAMMALECTE_DIR
                        Path to Grammalecte. Default uses $GRAMMALECTE_DIR
```
## Example
```
dgen table.csv
```
or
```
dgen table.csv dict.json
```

with `table.csv` looking like this

```
chat	chat	:N:m:s
chats	chat	:N:m:p
maison	maison	:N:f:s
maisons	maison	:N:f:p
```
