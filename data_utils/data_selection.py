import os
import shutil
import random
def process_images(source_dir, target_dir, select_count, max_gap=None):
    print(source_dir)
    folders = [folder for folder in os.listdir(source_dir) if os.path.isdir(os.path.join(source_dir, folder))]  # 获取所有子文件夹
    txt_file = os.path.join(os.path.dirname(source_dir), f"{os.path.basename(source_dir)}.txt")  # 假设txt文件名与源目录名相同
    print(txt_file)
    # 确保目标根目录存在且为文件夹，避免后续创建子目录时报 NotADirectoryError
    if os.path.exists(target_dir) and not os.path.isdir(target_dir):
        os.remove(target_dir)
    os.makedirs(target_dir, exist_ok=True)
    if os.path.exists(txt_file):
        shutil.copy(txt_file, target_dir)  # 复制txt文件到目标文件夹
    # print(folders)
    for folder in folders:  # 处理实际的文件夹
        folder_path = os.path.join(source_dir, folder)
        print(folder_path)
        if not os.path.exists(folder_path):
            continue
        
        images = [img for img in os.listdir(folder_path) if img.endswith(('.JPG', '.png','jpg'))]
        
        # 根据选择的张数进行过滤
        if len(images) < 5 and select_count > len(images):
            continue
        
        # 随机选择指定数量的图像
        if select_count == 2 and max_gap is not None:
            selected_images = []
            indices = random.sample(range(len(images)), len(images))  # 随机打乱索引
            for i in range(len(indices)):
                if len(selected_images) < select_count:
                    if not selected_images or (indices[i] - indices[selected_images[-1]]) <= max_gap:
                        selected_images.append(indices[i])
            selected_images = [images[i] for i in selected_images]
        else:
            selected_images = random.sample(images, min(select_count, len(images)))
        
        
        # 创建目标文件夹
        target_folder = os.path.join(target_dir, str(folder))
        if os.path.exists(target_folder) and not os.path.isdir(target_folder):
            os.remove(target_folder)
        os.makedirs(target_folder, exist_ok=True)
        for img in selected_images:
            shutil.copy(os.path.join(folder_path, img), target_folder)

# 设置源目录和目标目录
train_source = '../SICE/Dataset_Part1'  # 训练集路径
# train_source = '../MEFLUT_dataset/train'  # 训练集路径/
train_target = '../train_processed'  # 处理后的训练集路径
# 选择的张数
select_count = 3  # 可以是2, 3, 或4

# 处理训练集和测试集时添加间隔参数
process_images(train_source, train_target, select_count, max_gap=3)  # 训练集处理805个文件夹
