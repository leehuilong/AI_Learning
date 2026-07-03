import os
os.environ['HF_ENDPOINT'] = 'https://hf-mirror.com'
os.environ['HF_HUB_DISABLE_SYMLINKS_WARNING'] = '1' 

from datasets import load_dataset, DatasetDict

save_path = r"D:\AI_Learning\data\wikineural"
os.makedirs(os.path.dirname(save_path), exist_ok=True)

# 如果之前下载失败了，可能会有残留的空文件夹，这里强制清理一下
if os.path.exists(save_path) and not os.listdir(save_path):
    import shutil
    shutil.rmtree(save_path)

if os.path.exists(save_path):
    print(f"路径 {save_path} 已存在，跳过下载。")
else:
    print("正在下载 WikiNEuRal (多语言独立 Split 版)...")
    full_dataset = load_dataset("Babelscape/wikineural", "default")
    
    print("\n下载完成！正在提取纯英文数据 (train_en, test_en, val_en)...")
    
    # 【核心修复】：直接按名字提取英文 Split，并重命名为标准名称
    en_dataset = DatasetDict({
        "train": full_dataset["train_en"],
        "test": full_dataset["test_en"],
        "validation": full_dataset["val_en"]
    })
    
    print(f"✅ 提取完成！")
    print(f"训练集大小: {len(en_dataset['train'])} 句")
    print(f"验证集大小: {len(en_dataset['validation'])} 句")
    print(f"测试集大小: {len(en_dataset['test'])} 句")
        
    en_dataset.save_to_disk(save_path)
    print(f"✅ 处理完成！路径: {save_path}")