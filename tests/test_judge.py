from adjudication.judge import judge_finding


print("\n=== TEST 1: MISCONFIGURATION ===")
result = judge_finding("MISCONFIGURATION")
print(result)

print("\n=== TEST 2: MALICIOUS ===")
result = judge_finding("MALICIOUS")
print(result)

print("\n=== TEST 3: UNKNOWN ===")
result = judge_finding("UNKNOWN")
print(result)