from setuptools import find_packages , setup
from typing import List


HYPEN_E_DOT='-e .'

def Get_requirements(file_path:str) ->list[str]:
    '''
    this function will return the list 
    '''
    Requirements=[]
    with open (file_path) as file_obj :
        Requirements = file_obj.readline()
        Requirements = [req.replace("\n","") for req in Requirements ]

        if HYPEN_E_DOT in Requirements:
            Requirements.remove(HYPEN_E_DOT)

    return Requirements


setup(
    name="",
    version="",
    author="",
    author_email="",
    packages=find_packages(),
    install_requires=Get_requirements('requirements.txt')

)