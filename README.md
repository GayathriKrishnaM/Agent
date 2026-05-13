# Autonomous Insurance Claims Processing Agent

This project extracts key fields from simple FNOL PDF documents, validates missing mandatory fields, and recommends a routing decision.

## Approach

The solution keeps the logic simple and readable:

1. Extract text from each PDF with `pdfplumber`
2. Find labeled values using regular expressions
3. Validate mandatory fields
4. Apply routing rules
5. Save the result as JSON

## Project Structure

- `app/parser.py` extracts text from PDFs
- `app/extractor.py` extracts fields from the text
- `app/validator.py` checks for missing mandatory fields
- `app/router.py` applies routing rules
- `app/main.py` runs the batch process
- `main.py` is the top-level entry point

## Requirements

- Python 3.12+

Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

Place input PDFs inside the `samples/` folder, then run:

```bash
python main.py
```

JSON outputs will be created in the `output/` folder.
If any file fails during processing, the error details will be written to `logs/process.log`.

## Output Format

Each file produces JSON in this format:

```json
{
  "extractedFields": {},
  "missingFields": [],
  "recommendedRoute": "",
  "reasoning": ""
}
```

## Routing Rules

- If mandatory fields are missing -> `Manual Review`
- If description contains `fraud`, `staged`, or `inconsistent` -> `Investigation Flag`
- If claim type is `injury` -> `Specialist Queue`
- If estimated damage is below `25000` -> `Fast-track`
- Otherwise -> `Standard Processing`

## Assumptions

- The PDFs are text-based and not scanned images
- Input files use clear labels such as `Policy Number`, `Incident Date`, and `Estimated Damage`
- This version is designed for lightweight dummy/sample FNOL documents, not full enterprise form parsing

## Error Handling

- If one sample file fails, the remaining sample files will still continue processing
- Errors are logged to `logs/process.log`
- Cases such as missing files, unreadable PDFs, empty PDFs, invalid field values, and output write failures are handled and reported

## Value Validation

- Invalid dates are treated as invalid input
- Invalid times are treated as invalid input
- Negative amount values are treated as invalid input
- Invalid claim type text is treated as invalid input
- Invalid mandatory values lead to `Manual Review`
