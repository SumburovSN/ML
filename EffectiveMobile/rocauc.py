def get_confusion_matrix(y_true: list[int], y_score: list[float], threshold: float) -> dict[str, int]:
    confusion_matrix = {'tp': 0, 'fp': 0, 'tn': 0, 'fn': 0}
    for i in range(len(y_score)):
        if y_score[i] >= threshold:
            if y_true[i] == 1:
                confusion_matrix['tp'] += 1
            else:
                confusion_matrix['fp'] += 1
        else:
            if y_true[i] == 1:
                confusion_matrix['fn'] += 1
            else:
                confusion_matrix['tn'] += 1
    return confusion_matrix

def get_tpr(confusion_matrix: dict[str, int]) -> float:
    return confusion_matrix['tp'] / (confusion_matrix['tp'] + confusion_matrix['fn'])

def get_fpr(confusion_matrix: dict[str, int]) -> float:
    return confusion_matrix['fp'] / (confusion_matrix['fp'] + confusion_matrix['tn'])

def get_roc_auc(y_true: list[int], y_score: list[float]) -> dict[float, list[float]]:
    roc_auc = {}
    for score in y_score:
        confusion_matrix = get_confusion_matrix(y_true, y_score, score)
        roc_auc.update({score: [get_fpr(confusion_matrix), get_tpr(confusion_matrix)]})
    return roc_auc

def get_auc(roc_auc: dict[float, list[float]]) -> float:
    auc = 0.0
    sorted_items = sorted(roc_auc.items(), reverse=True)
    sorted_roc_auc = dict(sorted_items)
    sorted_points = list(sorted_roc_auc.values())
    for i in range(0, len(sorted_points)):
        if (i + 1) == len(sorted_points):
            break
        tpr1 = sorted_points[i][1]
        fpr1 = sorted_points[i][0]
        tpr2 = sorted_points[i + 1][1]
        fpr2 = sorted_points[i + 1][0]
        auc += 0.5 * (tpr1 + tpr2) * (fpr2 - fpr1)
    return auc

y_t = [1,0,1,0,1,1,1,1,0,0,0,1,0,0,0]
y_s = [0.95,0.9,0.85,0.8,0.75,0.7,0.65,0.6,0.55,0.5,0.45,0.4,0.35,0.3,0.25]

curve_dict = get_roc_auc(y_t, y_s)
print(curve_dict)

print(get_auc(curve_dict))
