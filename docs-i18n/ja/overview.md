---
translation_status: translated
template: overview.html
---

<br>

<p align="center">

</p>

<br>

<p align="center">


</p>

<!-- github-buttons -->

# 概要 { #overview }

L2M Manage は、AI モデルサービングと GPU インスタンスのプロビジョニングのためのオープンソース GPU クラスターマネージャーです。vLLM、SGLang、TensorRT-LLM、独自の推論エンジンを構成・オーケストレーションし、SSH でアクセスできる GPU インスタンスをオンデマンドで起動できます。

<div class="grid cards" markdown>

-   :material-server-network:{ .lg .middle .icon-blue } __複数 GPU クラスターの管理__

    ---

    オンプレミスサーバー、Kubernetes、クラウドプロバイダーにわたる GPU クラスターを管理します。モデルデプロイメントと GPU インスタンス向けの GPU 分割をサポートし、VRAM と計算リソースの配分を設定できます。

-   :material-engine-outline:{ .lg .middle .icon-green } __プラグイン可能な推論エンジン__

    ---

    vLLM、SGLang、TensorRT-LLM などの高性能推論エンジンを自動で構成します。必要に応じてカスタム推論エンジンも追加できます。

-   :material-speedometer:{ .lg .middle .icon-red } __推論性能の最適化__

    ---

    低レイテンシまたは高スループット向けの事前調整済みモードを提供します。Prefill/Decode 分離、プラットフォームが一元管理する共有 KV キャッシュ、投機的デコーディングをサポートします。

-   :material-chart-line:{ .lg .middle .icon-green } __組み込みベンチマーク__

    ---

    Auto Tune が同時実行数やリクエストレートを自動的に変化させ、ピークスループット、またはサービスレベル目標（SLO）を満たす最大同時実行数を探索します。

-   :material-server-outline:{ .lg .middle .icon-blue } __GPU インスタンス__

    ---

    開発、ファインチューニング、対話的なワークロード向けに、SSH でアクセスできる GPU インスタンスをオンデマンドで起動します。

-   :material-shield-check-outline:{ .lg .middle .icon-purple } __エンタープライズ水準の運用__

    ---

    自動障害復旧、負荷分散、監視、認証、アクセス制御をサポートします。

</div>

## アーキテクチャ { #architecture }

L2M Manage は、開発チーム、IT 組織、サービスプロバイダーが Model-as-a-Service を大規模に提供できるようにします。LLM、音声、画像、動画モデル向けの業界標準 API に対応しています。ユーザー認証とアクセス制御、GPU 性能・使用率のリアルタイム監視、トークン使用量と API リクエストレートの詳細な計測機能を内蔵しています。

下図は、1 台の L2M Manage サーバーでオンプレミスとクラウドにまたがる複数の GPU クラスターを管理する構成を示しています。L2M Manage スケジューラーは GPU を割り当ててリソース使用率を最大化し、適切な推論エンジンを選択して性能を最適化します。管理者は、統合された Grafana と Prometheus のダッシュボードからシステムの健全性とメトリクスを把握できます。



## クラスター全体をひと目で把握 { #cluster-visibility-at-a-glance }

[L2M Manage Enterprise](/help/enterprise/) の GPU クラスタートポロジービューでは、すべてのワーカー、GPU、モデルデプロイメントを 1 か所で俯瞰できます。使用率、割り当て、健全性の状態がリアルタイムに表示されます。



## 最適化された推論性能 { #optimized-inference-performance }

L2M Manage はエンジンの自動選択とパラメーターの最適化により、導入直後から優れた推論性能を提供します。下図は、vLLM のデフォルト設定に対するスループットの向上を示しています。



ベンチマーク手法と結果の詳細は、[推論性能ラボ](performance-lab/overview.md)をご覧ください。

L2M Manage の組み込みベンチマークで、デプロイメントが処理できる負荷を把握できます。**Auto Tune** が負荷を適応的に調整し、ピークスループット、またはサービスレベル目標（SLO）を満たす最大同時実行数を自動的に探索します。詳細なスループットとレイテンシのグラフがキャパシティプランニングを支援します。



## 対応アクセラレーター { #supported-accelerators }

L2M Manage は、AI 推論用のさまざまなアクセラレーターに対応しています。

<div class="logo-tile-grid">
    <div class="logo-tile" data-tooltip="NVIDIA GPU">

    </div>
    <div class="logo-tile" data-tooltip="AMD GPU">

    </div>
    <div class="logo-tile" data-tooltip="Ascend NPU">

    </div>
    <div class="logo-tile" data-tooltip="Hygon DCU">

    </div>
    <div class="logo-tile" data-tooltip="T-Head PPU">

    </div>
    <div class="logo-tile" data-tooltip="MetaX GPU">

    </div>
    <div class="logo-tile" data-tooltip="MThreads GPU">

    </div>
    <div class="logo-tile" data-tooltip="Iluvatar GPU">

    </div>
    <div class="logo-tile" data-tooltip="Cambricon MLU">

    </div>
    <div class="logo-tile" data-tooltip="Intel GPU">

    </div>
    <div class="logo-tile" data-tooltip="Denglin GPU">

    </div>
</div>

要件とセットアップ手順の詳細は、[インストール要件](installation/requirements.md)をご覧ください。

<!-- Modified for L2M Manage on 2026-12-30; see MODIFICATIONS.md. -->
