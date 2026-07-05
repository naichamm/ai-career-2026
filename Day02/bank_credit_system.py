companies = [
    {"name": "比亚迪", "credit": 850, "loan": 3000000},
    {"name": "华为", "credit": 920, "loan": 8000000},
    {"name": "中小企业A", "credit": 650, "loan": 2000000},
    {"name": "小微企业B", "credit": 720, "loan": 6000000}
]

#信用评级#
def get_credit_level(credit):
    if credit >=900:
        return "AAA"
    elif credit >=800:
        return "AA"
    elif credit >=700:
        return "A"
    else:
        return "风险客户"

#审批模式#
def get_approval(credit,loan):
    if credit <700 or loan > 5000000:
        return "人工审批"
    else:
        return "自动审批"

#类AI评分+增加评分理由#
def get_risk_score(credit,loan):
    score = credit * 0.6 - loan / 100000
    reason = []
    if credit >=850:
        reason.append("信用优秀")
    elif credit >=700:
        reason.append("信用良好")
    else:
        reason.append("信用较弱")

    if loan > 5000000:
        reason.append("贷款金额较高")
    else:
        reason.append("贷款压力正常")
    return score,reason

#决策系统#
def get_decision(score):
    if score >= 500:
        return "推荐放贷","风险低"
    elif score >= 300:
        return "人工审核","存在中等风险"
    else:
        return "拒绝","风险过高"

# count_AAA = 0
# count_manual = 0
# count_auto = 0

#授信审批报告生成#
def generate_report(name, credit, loan, score, decision, reason, decision_reason):
    report = f"""
    =======================
    信贷审批报告
    =======================
    企业名称：{name}
    信用评分：{credit}
    贷款金额：{loan}
    AI风险评分：{round(score,2)}

    风险分析：
    -{";".join(reason)}

    审批结果：{decision}
    原因说明：{decision_reason}

    ======================
    """
    return report


    
print("====银行AI风控系统 V5 ====")

for company in companies:
    name = company["name"]
    credit = company["credit"]
    loan = company["loan"]

#V1：信用评级、审批模式和统计数量
# level = get_credit_level(credit)
# approval = get_approval(credit,loan)
# print(name, "--", level, "--", approval)
    

# if level == "AAA":
#     count_AAA = count_AAA +1
    
# if approval == "人工审批":
#     count_manual = count_manual + 1
    
# if approval == "自动审批":
#     count_auto = count_auto +1
    
# print(f"总公司数量", len(companies))
# print(f"AAA数量", count_AAA)
# print(f"AAA数量", count_manual)
# print(f"AAA数量", count_auto)

    #V2:评分模型和决策
    score,reason = get_risk_score(credit, loan)
    decision, decision_reason = get_decision(score)
    report = generate_report(
        name, credit, loan, score, decision, reason, decision_reason)
    
    print(report)

    # print(name, "| 评分：", round(score,2))
    # print("评级理由：", "+".join(reason))
    # print("决策：", decision)
    # print("决策原因", decision_reason)

#手动模式测试#
# print("\n======手动模式=====")
# credit = float(input("请输入信用分："))
# loan = float(input("请输入贷款金额："))
# score = get_risk_score(credit, loan)
# decision = get_decision(score)

# print("评分结果：", round(score,2))
# print("审批结果", decision)


