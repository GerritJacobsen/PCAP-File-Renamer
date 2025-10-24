# PCAP-File-Renamer

A Python script that automatically renames packet capture (PCAP) files based on the timestamps of their first and last packets, making it easy to identify when network captures were recorded.

## Features

- 📅 Renames files with human-readable timestamps from first and last packets
- 📁 Supports recursive processing of subdirectories
- 🏷️ Option to preserve original filenames as prefix
- 🔍 Supports multiple PCAP formats (pcap, pcapng, cap)
- 🧪 Dry-run mode to preview changes before applying
- 💾 Memory-efficient for large capture files
- 🔄 Handles filename collisions automatically

## Requirements

- Python 3.6 or higher
- Scapy library

## Installation

### 1. Install Python (if not already installed)

**Debian/Ubuntu:**
```bash
sudo apt update
sudo apt install python3 python3-pip
```

**Other systems:** Download from [python.org](https://www.python.org/downloads/)

### 2. Install Scapy

```bash
pip3 install scapy
```

Or on Debian/Ubuntu:
```bash
sudo apt install python3-scapy
```

### 3. Download the script

Save `rename_pcaps.py` to a convenient location and make it executable:

```bash
chmod +x rename_pcaps.py
```

## Usage

### Basic Usage

```bash
# Rename all PCAP files in current directory (dry-run)
python3 rename_pcaps.py --dry-run

# Actually rename the files
python3 rename_pcaps.py
```

### Specify a Directory

```bash
# Process PCAP files in a specific directory
python3 rename_pcaps.py /path/to/pcaps
```

### Options

| Option | Short | Description |
|--------|-------|-------------|
| `--dry-run` | | Preview changes without renaming files |
| `--recursive` | `-r` | Process subdirectories recursively |
| `--keep-name` | `-k` | Keep original filename as prefix (spaces → underscores) |
| `--extensions` | | File extensions to process (default: pcap,pcapng,cap) |

### Examples

**Preview changes before renaming:**
```bash
python3 rename_pcaps.py --dry-run
```

**Process all subdirectories:**
```bash
python3 rename_pcaps.py --recursive
```

**Keep original filenames:**
```bash
python3 rename_pcaps.py --keep-name
```

**Combine options:**
```bash
python3 rename_pcaps.py -r -k --dry-run /path/to/captures
```

**Process only specific extensions:**
```bash
python3 rename_pcaps.py --extensions pcap,pcapng
```

## Output Format

### Without `--keep-name`:
```
Original: capture_001.pcap
Renamed:  20241024_1430_to_20241024_1438.pcap
```

### With `--keep-name`:
```
Original: Charles Prod PC.pcapng
Renamed:  Charles_Prod_PC_20241024_1430_to_20241024_1438.pcapng
```

### Format explanation:
- `YYYYMMDD_HHMM` - Date and time (year, month, day, hour, minute)
- First timestamp: when the first packet was captured
- Last timestamp: when the last packet was captured

## Installation for System-Wide Use

### Option 1: User bin directory (recommended)

```bash
mkdir -p ~/bin
cp rename_pcaps.py ~/bin/
chmod +x ~/bin/rename_pcaps.py

# Add to PATH if not already there
echo 'export PATH="$HOME/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

Now you can run it from anywhere:
```bash
rename_pcaps.py /path/to/captures
```

### Option 2: System-wide installation

```bash
sudo cp rename_pcaps.py /usr/local/bin/rename_pcaps
sudo chmod +x /usr/local/bin/rename_pcaps
```

## Troubleshooting

### "scapy is not installed"
Install Scapy:
```bash
pip3 install scapy
```

### "Permission denied"
Make the script executable:
```bash
chmod +x rename_pcaps.py
```

### "EDecimal object cannot be interpreted"
This has been fixed in the latest version. Make sure you're using the updated script.

### Name collisions
If multiple files would have the same name, the script automatically adds a counter:
```
file1_20241024_1430_to_20241024_1438.pcap
file1_20241024_1430_to_20241024_1438_1.pcap
file1_20241024_1430_to_20241024_1438_2.pcap
```

## Tips

1. **Always use `--dry-run` first** to preview changes before actually renaming files
2. **Backup important captures** before running the script
3. **Use `--keep-name`** if you want to preserve meaningful original filenames
4. **Process recursively** with `-r` if you have captures organized in subdirectories

## Example Workflow

```bash
# 1. Navigate to your captures directory
cd ~/Documents/network_captures

# 2. Preview what will be renamed
python3 rename_pcaps.py --dry-run --recursive --keep-name

# 3. If everything looks good, execute the rename
python3 rename_pcaps.py --recursive --keep-name

# 4. Verify the results
ls -lh
```

## License

This script is provided as-is for free use and modification.

## Contributing

Feel free to modify and improve this script for your needs. Common enhancements might include:
- Custom timestamp formats
- Filtering by date range
- Additional metadata in filenames (file size, packet count, etc.)
- Support for other capture formats

## Support

For issues with:
- **Scapy**: Visit [scapy.net](https://scapy.net)
- **Python**: Visit [python.org](https://www.python.org)
- **This script**: Check that you're using the latest version
