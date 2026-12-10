from datetime import timedelta

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import EquipmentForm, CategoryForm
from .models import Equipment, Loan, Category



# 一覧（ログイン不要）
def equipment_list(request):
    # すべての備品を取得
    items = Equipment.objects.select_related("category")

    # URLからカテゴリIDを取得
    category_id = request.GET.get("category")

    # カテゴリが指定されている場合だけ絞り込む
    if category_id:
        items = items.filter(category_id=category_id)

    # カテゴリの選択肢を取得
    categories = Category.objects.all()

    return render(
        request,
        "equipment/list.html",
        {
            "items": items,
            "categories": categories,
            "selected_category": category_id,
            "today": timezone.localdate(),
        }
    )


# 登録
@login_required
def equipment_create(request):
    if request.method == "POST":
        form = EquipmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("equipment:list")
    else:
        form = EquipmentForm()
    return render(request, "equipment/form.html", {"form": form})


# 編集（instance=item が「更新」の目印）
@login_required
def equipment_update(request, pk):
    item = get_object_or_404(Equipment, pk=pk)
    if request.method == "POST":
        form = EquipmentForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect("equipment:list")
    else:
        form = EquipmentForm(instance=item)
    return render(request, "equipment/form.html", {"form": form})


# 削除（GET は確認画面、POST で削除）
@login_required
def equipment_delete(request, pk):
    item = get_object_or_404(Equipment, pk=pk)
    if request.method == "POST":
        item.delete()
        return redirect("equipment:list")
    return render(request, "equipment/confirm_delete.html", {"item": item})


# 貸出（POST のときだけ状態を書き換える）

# 貸出処理
@login_required
def equipment_lend(request, pk):
    item = get_object_or_404(Equipment, pk=pk)

    if request.method == "POST" and item.status == "available":

        # 貸出期間を取得
        days = request.POST.get("days", "7")

        # 3日・7日・14日だけ許可
        if days not in ["3", "7", "14"]:
            days = "7"

        # 貸出履歴を作成
        Loan.objects.create(
            equipment=item,
            borrower=request.user,
            due_date=timezone.localdate() + timedelta(days=int(days)),
        )

        # 備品を貸出中に変更
        item.status = "lent"
        item.save()

    return redirect("equipment:list")




# 返却
@login_required
def equipment_return(request, pk):
    item = get_object_or_404(Equipment, pk=pk)

    if request.method == "POST":
        loan = item.current_loan

        if loan:
            loan.returned_at = timezone.now()
            loan.save()

        item.status = "available"
        item.save()

    return redirect("equipment:list")

@login_required
def my_loans(request):
    loans = Loan.objects.filter(
        borrower=request.user
    ).select_related("equipment")

    return render(
        request,
        "equipment/my_loans.html",
        {"loans": loans}
    )


# 自分の貸出履歴から返却
@login_required
def my_loan_return(request, pk):
    loan = get_object_or_404(
        Loan,
        pk=pk,
        borrower=request.user,
        returned_at__isnull=True
    )

    if request.method == "POST":
        loan.returned_at = timezone.now()
        loan.save()

        item = loan.equipment
        item.status = "available"
        item.save()

    return redirect("equipment:my_loans")


# 備品ごとの貸出履歴
@login_required
def equipment_history(request, pk):
    item = get_object_or_404(Equipment, pk=pk)

    loans = item.loans.select_related("borrower").all()

    return render(
        request,
        "equipment/history.html",
        {
            "item": item,
            "loans": loans,
        }
    )


# カテゴリ登録
@login_required
def category_create(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("equipment:list")
    else:
        form = CategoryForm()

    return render(
        request,
        "equipment/category_form.html",
        {"form": form, "title": "カテゴリ登録"}
    )


# カテゴリ編集
@login_required
def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == "POST":
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect("equipment:list")
    else:
        form = CategoryForm(instance=category)

    return render(
        request,
        "equipment/category_form.html",
        {"form": form, "title": "カテゴリ編集"}
    )


# カテゴリ削除
@login_required
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == "POST":
        category.delete()
        return redirect("equipment:list")

    return render(
        request,
        "equipment/category_confirm_delete.html",
        {"category": category}
    )
