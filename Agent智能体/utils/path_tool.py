import os

def get_project_root():
    #当前文件的绝对路径
    current_file=os.path.abspath(__file__)
    current_dir=os.path.dirname(current_file)

    project_root=os.path.dirname(current_dir)

    return project_root
#返回决定路径
def get_abs_path(relieve_root:str):
    project_root=get_project_root()
    return os.path.join(project_root,relieve_root)