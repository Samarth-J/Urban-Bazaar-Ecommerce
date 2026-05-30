import os
import re

templates_dir = r"c:\Users\samar\Downloads\ecommerce-m13-master\ecommerce-m13-master\src\main\resources\templates"

for root, dirs, files in os.walk(templates_dir):
    if 'fragments' in root:
        continue
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            original_content = content
            
            # 1. Replace ShopEase with UrbanBazaar
            content = content.replace("ShopEase", "UrbanBazaar")
            
            # 2. Inject CSS before </head> if not already there
            css_link = '<link rel="stylesheet" href="/css/urbanbazaar.css" />\n  </head>'
            if 'urbanbazaar.css' not in content:
                content = content.replace('</head>', css_link)
                
            # 3. Replace navbar
            nav_replacement = '<div th:replace="~{fragments/navbar :: navbar}"></div>'
            content = re.sub(r'<nav class="navbar">.*?</nav>', nav_replacement, content, flags=re.DOTALL)
            
            # 4. Replace footer
            footer_replacement = '<div th:replace="~{fragments/footer :: footer}"></div>'
            content = re.sub(r'<footer class="footer">.*?</footer>', footer_replacement, content, flags=re.DOTALL)
            
            if content != original_content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"Updated {file}")

print("Done!")
