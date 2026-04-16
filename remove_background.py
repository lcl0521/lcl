from PIL import Image
import os

# 图标文件列表
icons = ['胸部训练图标.jpg', '背部训练图标.jpg', '肩部训练图标.jpg']

for icon in icons:
    try:
        # 打开图片
        img = Image.open(icon)
        # 转换为 RGBA 模式
        img = img.convert('RGBA')
        
        # 获取像素数据
        data = img.getdata()
        new_data = []
        
        # 处理每个像素
        for item in data:
            # 如果像素接近白色，设置为透明
            if item[0] > 200 and item[1] > 200 and item[2] > 200:
                new_data.append((255, 255, 255, 0))
            else:
                new_data.append(item)
        
        # 保存处理后的图片
        img.putdata(new_data)
        new_icon = icon.replace('.jpg', '.png')
        img.save(new_icon, 'PNG')
        print(f'转换完成: {new_icon}')
    except Exception as e:
        print(f'处理 {icon} 时出错: {e}')
