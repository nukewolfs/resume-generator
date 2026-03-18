#!/usr/bin/env python3
"""
简历生成工具
痛点：写简历太麻烦，不知道怎么排版
"""
import os
import sys
from datetime import datetime

TEMPLATE = """
╔══════════════════════════════════════════════════════════════════╗
║                        个人简历                                   ║
╠══════════════════════════════════════════════════════════════════╣
║ 姓名: {name}          应聘职位: {job}         期望薪资: {salary}   ║
║ 电话: {phone}         邮箱: {email}                           ║
║ 地区: {location}                                                    ║
╠══════════════════════════════════════════════════════════════════╣
║ 👤 个人简介                                                     ║
║ {summary}                                                       ║
╠══════════════════════════════════════════════════════════════════╣
║ 💼 工作经历                                                     ║
{experience}
╠══════════════════════════════════════════════════════════════════╣
║ 🎓 教育背景                                                     ║
{education}
╠══════════════════════════════════════════════════════════════════╣
║ 🛠️ 技能专长                                                     ║
{skills}
╠══════════════════════════════════════════════════════════════════╣
║ 🏆 项目经验                                                     ║
{projects}
╚══════════════════════════════════════════════════════════════════╝
"""

def get_input(prompt, default=""):
    """获取输入"""
    if default:
        val = input(f"{prompt} [{default}]: ").strip()
        return val if val else default
    return input(f"{prompt}: ").strip()

def get_experience():
    """获取工作经历"""
    experiences = []
    print("\n📋 添加工作经历 (输入空行结束):")
    
    while True:
        company = get_input("  公司名称")
        if not company:
            break
        
        position = get_input("  职位")
        duration = get_input("  工作时间", "2020.01-至今")
        desc = get_input("  工作描述")
        
        experiences.append({
            'company': company,
            'position': position,
            'duration': duration,
            'description': desc
        })
    
    return experiences

def generate_resume():
    """生成简历"""
    print("="*50)
    print("📝 简历生成器 v1.0")
    print("="*50)
    print()
    
    # 基础信息
    data = {
        'name': get_input("姓名"),
        'job': get_input("应聘职位"),
        'salary': get_input("期望薪资", "面议"),
        'phone': get_input("手机号"),
        'email': get_input("邮箱"),
        'location': get_input("所在地区"),
        'summary': get_input("个人简介", "认真负责，学习能力强"),
    }
    
    # 工作经历
    data['experience'] = get_experience()
    
    # 教育背景
    print("\n🎓 教育背景:")
    data['education'] = get_input("  学校", "XX大学")
    data['education'] += " | " + get_input("  学历", "本科")
    data['education'] += " | " + get_input("  专业", "计算机")
    data['education'] += " | " + get_input("  毕业年份", "2020")
    
    # 技能
    print("\n🛠️ 技能专长 (用逗号分隔):")
    skills = get_input("  技能列表", "Python, JavaScript, MySQL")
    data['skills'] = ""
    for skill in skills.split(','):
        data['skills'] += f"  • {skill.strip()}\n"
    
    # 项目经验
    print("\n🏆 项目经验:")
    data['projects'] = ""
    project_name = get_input("  项目名称")
    if project_name:
        data['projects'] += f"  {project_name}\n"
        data['projects'] += f"    描述: {get_input('    项目描述')}\n"
        data['projects'] += f"    技术: {get_input('    使用技术')}\n"
    
    # 生成
    experience_text = ""
    for exp in data['experience']:
        experience_text += f"║ • {exp['company']} | {exp['position']} | {exp['duration']}\n"
        if exp['description']:
            experience_text += f"║   {exp['description']}\n"
    
    if not experience_text:
        experience_text = "║ 无\n"
    
    data['experience'] = experience_text
    
    resume = TEMPLATE.format(**data)
    
    # 保存
    filename = f"简历_{data['name']}_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(resume)
    
    print("\n" + "="*50)
    print(resume)
    print("="*50)
    print(f"\n✅ 简历已保存到: {filename}")

if __name__ == "__main__":
    generate_resume()
