print("=====计算结果=====")
loan_amount = input("请输入贷款金额：")
interest_rate = input("请输入年利率（%）：")
annual_interest = float(loan_amount) * float(interest_rate) /100

print(f"贷款金额：{loan_amount}元")
print(f"年利率：{interest_rate}%")
print(f"一年利息：{annual_interest}元")


