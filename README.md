# İki Kaplumbağa Launch Dosyası (`launch_py`)

Bu ROS 2 paketi, `turtlesim_node` ve `daire_param` düğümlerini `kt1` ve `kt2` namespace'leri altında farklı parametrelerle başlatan `iki_kaplumbaga.launch.py` launch dosyasını içerir. Temel parametreler `config/iki_kaplumbaga.yaml` dosyasından okunur, doğrusal hızlar komut satırından `hiz1` ve `hiz2` argümanlarıyla verilebilir.

## Derleme

```bash
cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash
```

## Çalıştırma

Varsayılan hızlarla (`hiz1:=2.0`, `hiz2:=1.0`):

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py
```

Komut satırından farklı hız argümanları vererek:

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=3.0 hiz2:=1.2
```

## Kontrol Komutları

```bash
ros2 node list
ros2 topic list
ros2 param list
rqt_graph
```

## rqt_graph Çıktısı

![rqt_graph](rqt_graph.png)
