# Student Notebook PDF Generator

This Python program generates customized student notebooks in PDF format, ready for printing. It uses topic and page information from a CSV file to create notebook pages with headers, lines, and footers.

## Features

- Create printable PDF notebooks with custom topics and page counts
- Each topic is styled with a dark blue header and light gray footer
- Easy to modify for different notebook formats

## Usage

1. Prepare a `topics.csv` file with columns: `Topic` and `Pages`.
2. Run the program:
   ```
   python main.py
   ```
3. The output PDF (`output.pdf`) will be generated in the project directory.

## Future Improvements

- Add a GUI for users to select notebook style, topics, page count, and format
- Support for more notebook templates and customization options

## Requirements

- Python 3.x
- [fpdf](https://pypi.org/project/fpdf/)
- [pandas](https://pypi.org/project/pandas/)

Install dependencies:
```
pip install fpdf pandas
```
## License

MIT License
