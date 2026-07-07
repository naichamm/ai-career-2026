import csv

#=============
#模型参数（Model Config)
#=============
credit_weight = 0.6
loan_divisor = 100000
tech_score = 30
manufacrue_score = 10
service_score = 0
retail_score = -10

def get_industry_score(industry):
    if industry == "tech":
        score = tech_score
    elif industry == "service":
        score = service_score
    elif industry == "retail":
        score = retail_score
    elif industry == "manufacture":
        score = manufacrue_score
    else:
        score = 0
    return score


def get_credit_score(credit):
    score = credit * credit_weight
    return score

def get_loan_score(loan):
    score = -loan/loan_divisor
    return score

def get_risk_score(industry,credit,loan):
    score = get_industry_score(industry) + get_credit_score(credit) + get_loan_score(loan)
    return score


with open("Day04/data.csv", encoding = "utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        name = row["name"]
        credit = int(row["credit"])
        loan = int(row["loan"])
        industry = row["industry"]
        industry_score= get_industry_score(industry)
        credit_score = get_credit_score(credit)
        loan_score = get_loan_score(loan)
        total_score = industry_score + credit_score + loan_score

        print("==================")
        print(f"企业：{name}")
        print()
        print(f"行业分数:{industry_score}")
        print(f"信用分数:{credit_score}")
        print(f"贷款分数:{loan_score}")
        print()
        print(f"总分数:{total_score}")
        print("==================")