import pandas as pd
from django.shortcuts import render
from .models import ExcelData
from .forms import UploadExcelForm

def upload_excel_view(request):
    if request.method == 'POST':
        form = UploadExcelForm(request.POST, request.FILES)
        if form.is_valid():
            excel_file = request.FILES['excel_file']
            df = pd.read_excel(excel_file)

            for _, row in df.iterrows():
                ExcelData.objects.create(
                    column1=row['Column1'],
                    column2=row['Column2'],
                    column3=row['Column3'],
                    column4=row['Column4'],
                    column5=row['Column5'],
                    column6=row['Column6'],
                    column7=row['Column7'],
                    column8=row['Column8']
                )

            return render(request, 'upload_success.html')

    else:
        form = UploadExcelForm()

    return render(request, 'myapp/upload_excel.html', {'form': form})

