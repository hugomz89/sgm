import openpyxl

class ExcelImporter:
    def __init__(self, model, field_map, preprocessors=None):
        self.model = model
        self.field_map = field_map
        self.preprocessors = preprocessors or {}

    def import_file(self, file):
        wb = openpyxl.load_workbook(file)
        sheet = wb.active

        errors = []
        created = 0
        updated = 0

        headers = [cell.value for cell in sheet[1] if cell.value]

        valid_columns = [h for h in headers if h in self.field_map]
        if not valid_columns:
            return 0, 0, ["El archivo no contiene encabezados válidos."]

        print("HEADERS ENCONTRADOS:", headers)
        print("FIELD_MAP:", self.field_map)
        print("VALID_COLUMNS:", valid_columns)

        for i, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2):

            if not any(row):
                continue

            data = {}

            for col_index, header in enumerate(headers):
                if header not in self.field_map:
                    continue

                model_field = self.field_map[header]
                value = row[col_index] if col_index < len(row) else None

                if value in ("", None):
                    value = None

                if header in self.preprocessors and value is not None:
                    value = self.preprocessors[header](value)

                data[model_field] = value

            
            if not data.get("codigo"):
                errors.append(f"Fila {i}: no tiene código.")
                continue

            if not data.get("estado"):
                data["estado"] = self.model.en_servicio

            try:
                codigo = data.pop("codigo")

                obj, created_obj = self.model.objects.update_or_create(
                    codigo=codigo,
                    defaults=data
                )

                if created_obj:
                    created += 1
                else:
                    updated += 1

            except Exception as e:
                errors.append(f"Fila {i}: error al guardar: {str(e)}")

        return created, updated, errors
    
"""
class ExcelImporter1:
    def __init__(self, model, field_map, preprocessors=None):
        self.model = model
        self.field_map = field_map
        self.preprocessors = preprocessors or {}

    def import_file(self, file):
        wb = openpyxl.load_workbook(file)
        sheet = wb.active

        errors = []
        created = 0
        updated = 0

        headers = [cell.value for cell in sheet[1] if cell.value]

        valid_columns = [h for h in headers if h in self.field_map]
        if not valid_columns:
            return 0, 0, ["El archivo no contiene encabezados válidos."]

        print("HEADERS ENCONTRADOS:", headers)
        print("FIELD_MAP:", self.field_map)
        print("VALID_COLUMNS:", valid_columns)

        for i, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2):

            if not any(row):
                continue

            data = {}

            for col_index, header in enumerate(headers):
                if header not in self.field_map:
                    continue

                model_field = self.field_map[header]
                value = row[col_index] if col_index < len(row) else None

                if value in ("", None):
                    value = None

                if header in self.preprocessors and value is not None:
                    value = self.preprocessors[header](value)

                data[model_field] = value

            print(data)
            
            if not data.get("activo"):
                errors.append(f"Fila {i}: no tiene código.")
                print(errors)
                continue

            if not data.get("estado"):
                errors.append(f"Fila {i}: no tiene código.")
            print(errors)
   
            try:
                codigo = data.pop("activo")
                print(codigo)

                obj, created_obj = self.model.objects.update_or_create(
                    codigo=codigo,
                    defaults=data
                )

                if created_obj:
                    created += 1
                else:
                    updated += 1

            except Exception as e:
                errors.append(f"Fila {i}: error al guardar: {str(e)}")

        return created, updated, errors
"""


from django.utils.text import slugify

class ExcelImporter1:
    def __init__(self, model, field_map, preprocessors=None):
        self.model = model
        self.field_map = field_map
        self.preprocessors = preprocessors or {}

    def import_file(self, file):
        wb = openpyxl.load_workbook(file)
        sheet = wb.active

        errors = []
        created = 0
        updated = 0

        headers = [cell.value for cell in sheet[1] if cell.value]

        valid_columns = [
            h for h in headers
            if h in self.field_map
        ]

        if not valid_columns:
            return 0, 0, [
                "El archivo no contiene encabezados válidos."
            ]

        print("HEADERS ENCONTRADOS:", headers)
        print("FIELD_MAP:", self.field_map)
        print("VALID_COLUMNS:", valid_columns)

        for i, row in enumerate(
            sheet.iter_rows(min_row=2, values_only=True),
            start=2
        ):

            if not any(row):
                continue

            data = {}

            for col_index, header in enumerate(headers):

                if header not in self.field_map:
                    continue

                model_field = self.field_map[header]

                value = (
                    row[col_index]
                    if col_index < len(row)
                    else None
                )

                if value in ("", None):
                    value = None

                if (
                    header in self.preprocessors
                    and value is not None
                ):
                    value = self.preprocessors[header](value)

                data[model_field] = value

            print(f"FILA {i}: {data}")


            if not data.get("activo"):
                errors.append(
                    f"Fila {i}: no tiene activo."
                )
                continue

            try:
                activo = data["activo"]

 
                data["slug"] = slugify(
                    f"{data.get('fecha')}-{activo.codigo}"
                )

                print(f"GUARDANDO FILA {i}: {data}")

                obj, created_obj = self.model.objects.update_or_create(
                    fecha=data.get("fecha"),
                    activo=activo,
                    defaults=data
                )

                if created_obj:
                    created += 1
                    print(f"Fila {i}: CREADA")
                else:
                    updated += 1
                    print(f"Fila {i}: ACTUALIZADA")

            except Exception as e:
                errors.append(
                    f"Fila {i}: error al guardar: {str(e)}"
                )
                print(
                    f"ERROR FILA {i}: {str(e)}"
                )

        return created, updated, errors




"""
class ExcelImporter:
    def __init__(self, model, field_map, preprocessors=None):
        self.model = model
        self.field_map = field_map
        self.preprocessors = preprocessors or {}

    def import_file(self, file):
        wb = openpyxl.load_workbook(file)
        sheet = wb.active

        errors = []
        created = 0
        updated = 0

        headers = [cell.value for cell in sheet[1] if cell.value]

        valid_columns = [h for h in headers if h in self.field_map]
        if not valid_columns:
            return 0, 0, ["El archivo no contiene encabezados válidos."]

        for i, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2):

            if not any(row):
                continue

            data = {}

            for col_index, header in enumerate(headers):
                if header not in self.field_map:
                    continue

                model_field = self.field_map[header]
                value = row[col_index] if col_index < len(row) else None

                if value in ("", None):
                    value = None

                if header in self.preprocessors and value is not None:
                    value = self.preprocessors[header](value)

                data[model_field] = value

            if not data.get("codigo"):
                errors.append(f"Fila {i}: no tiene código.")
                continue

            if not data.get("estado"):
                data["estado"] = self.model.en_servicio

            try:
                codigo = data.pop("codigo")

                obj, was_created = self.model.objects.update_or_create(
                    codigo=codigo,
                    defaults=data
                )

                if was_created:
                    created += 1
                else:
                    updated += 1

            except Exception as e:
                errors.append(f"Fila {i}: {str(e)}")

        return created, updated, errors
"""