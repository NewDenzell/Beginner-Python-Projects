def calculate_total(loot_list):
    for num in loot_list:
        return sum(loot_list)


loot = []
for rounds in range(1,4):
    collected = (int(input("ahoy mate how much doubloons did you plunder in ye village ")))
    loot.append(collected)

final_score = calculate_total(loot)
print("On yers first plunder, yall's crew got", loot[0], ". Ye second bargain's got yer", loot[1], ", and ye last jolly good plunder's mades the crew", loot[2], "doubloons")
print("Yers crew got", final_score, "doubloons! Alas a hefty amount!")

if final_score >= 300:
    print("Golly gee, captain! We can even upgrade ye boat's hull with this plunder's gold!")
elif final_score >= 200:
    print("Ahoy! A jooly well plunder this time crew!")
else:
    print("Yarr! Nevermind me matey! Ye gold ain't enough to cover ye skewers for tonight!")

        
