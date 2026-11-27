"""260461开放资源包的轻量指标示例。仅依赖标准库，可直接运行。"""
from __future__ import annotations
from typing import Iterable, Sequence

def precision_recall(y_true: Sequence[int], y_pred: Sequence[int]):
    tp=sum(1 for a,b in zip(y_true,y_pred) if a==1 and b==1)
    fp=sum(1 for a,b in zip(y_true,y_pred) if a==0 and b==1)
    fn=sum(1 for a,b in zip(y_true,y_pred) if a==1 and b==0)
    return (tp/(tp+fp) if tp+fp else 0.0, tp/(tp+fn) if tp+fn else 0.0)

def iou(pred: Iterable, truth: Iterable):
    p=set(pred); t=set(truth); u=p|t
    return len(p&t)/len(u) if u else 1.0

def dice(pred: Iterable, truth: Iterable):
    p=set(pred); t=set(truth)
    return 2*len(p&t)/(len(p)+len(t)) if p or t else 1.0

def mean_iou(pred_masks, truth_masks):
    vals=[iou(p,t) for p,t in zip(pred_masks,truth_masks)]
    return sum(vals)/len(vals) if vals else 0.0

def mean_absolute_error(y_true, y_pred):
    vals=[abs(float(a)-float(b)) for a,b in zip(y_true,y_pred)]
    return sum(vals)/len(vals) if vals else 0.0

if __name__ == '__main__':
    p,r=precision_recall([1,1,0,0],[1,0,1,0])
    assert round(p,4)==0.5 and round(r,4)==0.5
    assert round(iou([1,2],[2,3]),4)==round(1/3,4)
    assert round(dice([1,2],[2,3]),4)==round(0.5,4)
    print('metrics_utils smoke test passed')
