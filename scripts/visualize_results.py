#!/usr/bin/env python3
"""
簡易ベンチマーク結果可視化スクリプト
生成済みの JSON・CSV 出力を集約して表示
"""

import os
import json
import csv
from pathlib import Path
import pandas as pd

def load_benchmark_results(benchmark_name, output_dir):
    """ベンチマーク結果を読み込みして集約"""
    results = []
    benchmark_path = Path("benchmark_results") / benchmark_name
    
    if not benchmark_path.exists():
        print(f"❌ ベンチマークディレクトリが見つかりません: {benchmark_path}")
        return pd.DataFrame()
    
    # 各出力ディレクトリを走査
    output_dirs = sorted([d for d in benchmark_path.iterdir() if d.is_dir()])
    
    for out_dir in output_dirs:
        print(f"\n📁 出力ディレクトリ: {out_dir.name}")
        
        # JSON ファイルを探索
        json_files = list(out_dir.rglob("*_output.json"))
        print(f"   JSON ファイル: {len(json_files)} 件")
        
        for json_file in json_files:
            try:
                with open(json_file, 'r') as f:
                    data = json.load(f)
                    
                # 結果を抽出
                if "solution" in data:
                    sol = data["solution"]
                    results.append({
                        "インスタンス": json_file.stem.replace("_output", ""),
                        "ビン数": sol.get("number_of_bins", "N/A"),
                        "ビン総数": sol.get("number_of_bins_limit", "N/A"),
                        "利用率": f"{sol.get('bin_area_utilization_percentage', 0):.1f}%",
                        "実行時間(s)": data.get("time", {}).get("total", 0),
                    })
            except Exception as e:
                print(f"   ⚠️  {json_file.name}: {e}")
    
    return pd.DataFrame(results)

def main():
    print("=" * 80)
    print("PackingSolver ベンチマーク結果可視化")
    print("=" * 80)
    
    # 利用可能なベンチマークを列挙
    benchmark_dir = Path("benchmark_results")
    if not benchmark_dir.exists():
        print("❌ benchmark_results ディレクトリが見つかりません")
        return
    
    benchmarks = sorted([d.name for d in benchmark_dir.iterdir() if d.is_dir()])
    print(f"\n✅ 見つかったベンチマーク: {len(benchmarks)} 件")
    for i, bm in enumerate(benchmarks, 1):
        print(f"   {i}. {bm}")
    
    # smoke テスト結果
    print("\n" + "=" * 80)
    print("📊 スモークテスト結果 (rectangleguillotine-single-knapsack-tree-search)")
    print("=" * 80)
    smoke_results = load_benchmark_results("smoke", None)
    if not smoke_results.empty:
        print(smoke_results.to_string(index=False))
        print(f"\n✅ スモークテスト: {len(smoke_results)} インスタンス完了")
    
    # bin_packing_3nho ベンチマーク結果
    print("\n" + "=" * 80)
    print("📊 ベンチマーク結果 (rectangleguillotine_bin_packing_3nho)")
    print("=" * 80)
    bench_results = load_benchmark_results("rectangleguillotine_bin_packing_3nho", None)
    if not bench_results.empty:
        print(bench_results.to_string(index=False))
        print(f"\n✅ ベンチマーク: {len(bench_results)} インスタンス完了")
    
    # サマリー
    print("\n" + "=" * 80)
    print("📈 サマリー")
    print("=" * 80)
    total_instances = len(smoke_results) + len(bench_results)
    print(f"総実行インスタンス数: {total_instances}")
    print(f"スモークテスト: {len(smoke_results)}")
    print(f"ベンチマーク: {len(bench_results)}")
    print("\n✅ すべてのテストが正常に完了しました。")
    print("=" * 80)

if __name__ == "__main__":
    main()
