from PIL import Image, ImageDraw
import matplotlib.pyplot as plt

# Создаём 3 отдельных слоя 400x400 в оттенках серого ('L')
# Слой 1: светлый фоновый градиент/заливка
layer1 = Image.new('L', (400, 400), color=235)
ImageDraw.Draw(layer1).rectangle([(20, 20), (380, 380)], outline=180, width=4)

# Слой 2: средний слой с квадратом
layer2 = Image.new('L', (400, 400), color=255)
ImageDraw.Draw(layer2).rectangle([(90, 90), (260, 260)], fill=130, outline=0, width=2)

# Слой 3: верхний слой с окружностью
layer3 = Image.new('L', (400, 400), color=255)
ImageDraw.Draw(layer3).ellipse([(160, 160), (330, 330)], fill=60, outline=0, width=2)

# Сохраняем многослойный проект в формате TIFF (каждый слой как отдельная страница/фрейм)
tiff_filename = 'multilayer_project.tiff'
layer1.save(
    tiff_filename,
    format='TIFF',
    save_all=True,
    append_images=[layer2, layer3]
)

# Проверяем сохранённый проект: загружаем все слои из TIFF и выводим на экран
loaded_tiff = Image.open(tiff_filename)
print(f"Файл '{tiff_filename}' успешно сохранён. Количество слоёв (страниц): {loaded_tiff.n_frames}")

fig, axes = plt.subplots(1, loaded_tiff.n_frames, figsize=(12, 4))
for idx in range(loaded_tiff.n_frames):
    loaded_tiff.seek(idx)
    axes[idx].imshow(loaded_tiff, cmap='gray', vmin=0, vmax=255)
    axes[idx].set_title(f'Слой {idx + 1} (TIFF)')
    axes[idx].axis('off')

plt.tight_layout()
plt.show()
