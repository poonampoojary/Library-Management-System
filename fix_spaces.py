import os

folder = 'c:/Users/Poonam/OneDrive/Desktop/library management/templates'

print(f"Scanning folder: {folder}")

if not os.path.exists(folder):
    print("Folder not found!")
    exit(1)

for filename in os.listdir(folder):
    if filename.endswith('.html'):
        path = os.path.join(folder, filename)
        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Replace 'url_for(" ' with 'url_for("'
            new_content = content.replace('url_for(" ', 'url_for("')
            
            # Also handle single quotes if any: 'url_for(' ' -> 'url_for('
            new_content = new_content.replace("url_for(' ", "url_for('")

            if content != new_content:
                print(f"Fixing {filename}")
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
            else:
                print(f"No changes for {filename}")
                
        except Exception as e:
            print(f"Error processing {filename}: {e}")
