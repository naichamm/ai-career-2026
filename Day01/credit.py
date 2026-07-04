credit_score = float(input("请输入企业信用评分："))
if credit_score  >=900:
    print (f"信用等级：AAA")
elif credit_score  >=800:
    print (f"信用等级：AA")
elif credit_score  >=700:
    print (f"信用等级：A")
else:
    print (f"风险客户")
    