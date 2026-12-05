import os

import matplotlib.pyplot as plt
import numpy as np
from scipy import integrate


class ClothoidCurve:
    """クロソイド曲線を計算・描画するクラス"""
    
    def __init__(self, curve_length, radius, angle_deg, clothoid_param=100):
        """
        クロソイドカーブのパラメータを初期化
        通常は直接インスタンス化せず、各from_*ファクトリメソッドを使用してください。
        
        Args:
            curve_length (float): 曲線の長さ (L)
            radius (float): 曲線の半径 (R)
            angle_deg (float): 角度（度数法） (deg)
            clothoid_param (float, optional): クロソイド曲線のパラメータ (a)
        """
        self.curve_length = curve_length
        self.radius = radius
        self.angle_deg = angle_deg
        self.clothoid_param = clothoid_param
        
        # 現在のパラメータを表示
        self._print_parameters()

    @classmethod
    def from_radius_and_angle(cls, radius, angle_deg, clothoid_param=100):
        """
        半径 (R) と 角度 (deg) からクロソイド曲線を生成します
        """
        angle_rad = np.deg2rad(angle_deg)
        curve_length = 2 * radius * angle_rad
        return cls(curve_length=curve_length, radius=radius, angle_deg=angle_deg, clothoid_param=clothoid_param)

    @classmethod
    def from_length_and_radius(cls, curve_length, radius, clothoid_param=100):
        """
        曲線長 (L) と 半径 (R) からクロソイド曲線を生成します
        """
        angle_rad = curve_length / (2 * radius)
        angle_deg = np.degrees(angle_rad)
        return cls(curve_length=curve_length, radius=radius, angle_deg=angle_deg, clothoid_param=clothoid_param)

    @classmethod
    def from_length_and_angle(cls, curve_length, angle_deg, clothoid_param=100):
        """
        曲線長 (L) と 角度 (deg) からクロソイド曲線を生成します
        """
        angle_rad = np.deg2rad(angle_deg)
        radius = curve_length / (2 * angle_rad)
        return cls(curve_length=curve_length, radius=radius, angle_deg=angle_deg, clothoid_param=clothoid_param)
    
    def calculate_curve(self, step=0.01):
        """
        クロソイド曲線の座標を計算
        
        Args:
            step (float): 計算の刻み幅
            
        Returns:
            tuple: x座標とy座標の配列
        """
        arc_lengths = np.arange(0, self.curve_length, step)
        dx_ds, dy_ds = self._compute_tangent_vectors(arc_lengths)
        x_coords = self._cumulative_integrate(dx_ds, arc_lengths)
        y_coords = self._cumulative_integrate(dy_ds, arc_lengths)
        return x_coords, y_coords

    def plot_curve(self, x_coords, y_coords, output_dir='output', show_plot=False):
        """
        曲線を描画し画像として保存
        
        Args:
            x_coords (numpy.ndarray): x座標の配列
            y_coords (numpy.ndarray): y座標の配列
            output_dir (str): 出力ディレクトリ
            show_plot (bool): プロットを表示するかどうか
        """
        axis_limit = self._calculate_axis_limit(x_coords, y_coords)
        self._render_figure(x_coords, y_coords, axis_limit)
        self._save_figure(output_dir)

        if show_plot:
            plt.show()

        plt.close()

    def _print_parameters(self):
        """現在のパラメータ値を表示"""
        print(f"パラメータ設定:")
        print(f"  曲線長さ (L): {self.curve_length:.2f}")
        print(f"  半径 (R): {self.radius:.2f}")
        print(f"  角度 (deg): {self.angle_deg:.2f}")
        print(f"  クロソイドパラメータ (a): {self.clothoid_param}")

    def _compute_tangent_vectors(self, arc_lengths):
        """パラメトリック方程式から単位接線ベクトル成分を計算"""
        tangent_angles = arc_lengths**2 / self.clothoid_param
        dx_ds = np.cos(tangent_angles)
        dy_ds = np.sin(tangent_angles)
        return dx_ds, dy_ds

    @staticmethod
    def _cumulative_integrate(values, arc_lengths):
        """数値積分で累積値を計算"""
        if hasattr(integrate, 'cumulative_trapezoid'):
            return integrate.cumulative_trapezoid(values, arc_lengths, initial=0)
        return integrate.cumtrapz(values, arc_lengths, initial=0)

    def _calculate_axis_limit(self, x_coords, y_coords):
        """描画範囲の上限値を曲線のサイズに合わせて動的に計算"""
        max_x = np.max(x_coords) if len(x_coords) > 0 else 10
        max_y = np.max(y_coords) if len(y_coords) > 0 else 10
        return max(max_x, max_y, self.radius) * 1.15

    def _render_figure(self, x_coords, y_coords, axis_limit):
        """曲線と補助線をMatplotlibのFigureに描画"""
        plt.figure(figsize=(8, 8))
        plt.xlim(0, axis_limit)
        plt.ylim(0, axis_limit)
        plt.grid(True)
        plt.axhline(y=self.radius, color='red', linestyle='--', label=f'R = {self.radius:.2f}')
        plt.plot(x_coords, y_coords, label=f'Clothoid: R={self.radius:.2f}, angle={self.angle_deg:.2f}°')
        plt.title(f'Clothoid Curve\nL={self.curve_length:.2f}, R={self.radius:.2f}, angle={self.angle_deg:.2f}°, a={self.clothoid_param}')
        plt.xlabel('X')
        plt.ylabel('Y')
        plt.legend()

    def _save_figure(self, output_dir):
        """描画したFigureをPNG画像として保存"""
        os.makedirs(output_dir, exist_ok=True)
        filename = f'clothoid_L{self.curve_length:.1f}_R{self.radius:.1f}_deg{self.angle_deg:.1f}_a{self.clothoid_param}.png'
        output_path = os.path.join(output_dir, filename)
        plt.savefig(output_path)
        print(f'曲線を保存しました: {output_path}')


def main():
    """メイン関数"""
    print('クロソイド曲線の計算を開始します')
    
    for curve in create_sample_curves():
        x_coords, y_coords = curve.calculate_curve()
        curve.plot_curve(x_coords, y_coords)
    
    print('すべての曲線の計算と描画が完了しました')


def create_sample_curves():
    """様々なパラメータでサンプル用のクロソイド曲線リストを生成"""
    return [
        # R と deg を指定
        ClothoidCurve.from_radius_and_angle(radius=5, angle_deg=90),
        
        # R を変更
        ClothoidCurve.from_radius_and_angle(radius=10, angle_deg=90),
        
        # deg を変更
        ClothoidCurve.from_radius_and_angle(radius=5, angle_deg=60),
        
        # a を変更
        ClothoidCurve.from_radius_and_angle(radius=5, angle_deg=90, clothoid_param=50),
        
        # L と deg を指定 (R が計算される)
        ClothoidCurve.from_length_and_angle(curve_length=15, angle_deg=90),
        
        # L と R を指定 (deg が計算される)
        ClothoidCurve.from_length_and_radius(curve_length=15, radius=5),
        
        # L と deg を指定 (R が計算される)
        ClothoidCurve.from_length_and_angle(curve_length=15, angle_deg=45)
    ]


if __name__ == '__main__':
    main()
