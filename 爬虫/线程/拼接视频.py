import os.path
import shutil
#
# def fb(file_name):
#     # shutil.rmtree(temp_folder)
#     with open(f"C:/Users/29787/Desktop/猫之名/第{file_name}.mp4","wb") as f:
#         for i in range(200):
#             str1=f"{i:07d}"
#             path="C:/Users/29787/Desktop/猫之名/file_name/{str1}.ts"
#             if os.path.exists(path):
#                 with open(path,'rb') as f1:
#                     f.write(f1.read())
#     shutil.rmtree("C:/Users/29787/Desktop/猫之名/file_name")
# fb('01')
import os.path
import shutil


def fb(file_name):
    # 1. 定义正确的路径（动态嵌入file_name变量，不是硬编码）
    # 合并后的视频文件路径（补充.mp4扩展名，否则无法播放）
    merge_file_path = f"C:/Users/29787/Desktop/延禧攻略/第{file_name}集.mp4"
    # 临时TS文件夹路径（对应集数，比如file_name=01时，路径是01文件夹）
    temp_folder = f"C:/Users/29787/Desktop/延禧攻略/{file_name}"
    # 每集TS分片总数（之前确认是184，不是200）
    ts_total = 800

    try:
        # 2. 合并TS分片（用wb模式覆盖，避免追加旧内容）
        with open(merge_file_path, 'wb') as f:
            for i in range(ts_total):
                str1 = f"{i:07d}"  # 生成7位补零的分片序号（0000000~0000183）
                # 单个TS分片的路径（动态嵌入file_name和str1）
                ts_file_path = f"C:/Users/29787/Desktop/延禧攻略/{file_name}/{str1}.ts"

                if os.path.exists(ts_file_path):
                    with open(ts_file_path, 'rb') as f1:
                        f.write(f1.read())
                    print(f"✅ 已合并：{str1}.ts")
                else:
                    print(f"⚠️  缺失分片：{ts_file_path}（合并后视频可能无法播放）")

        # 3. 删除临时文件夹（先判断是否存在，避免报错）
        if os.path.exists(temp_folder):
            shutil.rmtree(temp_folder)
            print(f"\n🗑️  成功删除临时文件夹：{temp_folder}")
        else:
            print(f"\n⚠️  临时文件夹不存在：{temp_folder}（无需删除）")

        print(f"🎉 合并完成！视频文件：{merge_file_path}")

    except Exception as e:
        print(f"\n❌ 执行失败：{str(e)}")


# 调用函数：合并第01集并删除对应临时文件夹
for i in range(1,70):
    fb(f"{i:02d}")

