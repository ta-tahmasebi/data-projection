# Dimensionality Reduction Visualizer

When you have a dataset with hundreds or thousands of dimensions, it is very hard to understand its structure or check patterns visually. How can you explore 1000-dimensional data and get an overall view of its structure? This tool helps you do exactly that.

The Dimensionality Reduction Visualizer is a Python web application that allows you to explore high-dimensional datasets interactively. First, it reduces your data to a user-specified number of dimensions using methods such as PCA, UMAP, or Isomap. Then, it further reduces the result to 2D and 3D projections, so you can visualize clusters, patterns, and relationships in your data at a glance.

---

## How to Use

1. **Run the app**  
   Launch the application by running:  
   ```bash
   python main.py
    ```
    This will open a web page in your browser where you can interact with the app.

2. **Upload your dataset**
   On the web page, use the file uploader to select a CSV file containing your dataset. If you want to change the dataset, **reload** the page and upload a new CSV.

3. **CSV format**

   * Each row represents one data point.
   * Each column represents a numeric feature.
   * Optionally, include a column named `label` to categorize or color the points in the visualization.
   * Example structure:

   | feature1 | feature2 | feature3 | label |
   | -------- | -------- | -------- |-------|
   | 0.5      | 1.2      | 3.4      | 1     |
   | 2.3      | 0.7      | 1.1      | 2     |

4. **Adjust parameters**

   * Choose the target number of dimensions (`k`) for the initial reduction.
   * Select the reduction method for `k` dimensions and for 2D/3D visualization (PCA, UMAP, or Isomap).
   * Toggle 2D and 3D plots and click **Recalculate plots** to update the visualizations.

5. **Optional: use ready datasets**
   If you don’t have a CSV prepared, you can use the `export.py` script to download datasets like MNIST, Fashion-MNIST, Iris, Wine, or Digits, which are already formatted correctly for the app.

---

## Examples
<table width="100%">
  <tr>
    <td align="center">
      <img src="images/Fashion-MNIST.png" style="max-width:100%; height:auto;" />
      <br/>
      <strong>Fashion-MNIST</strong>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="images/MNIST.png" style="max-width:100%; height:auto;" />
      <br/>
      <strong>MNIST</strong>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="images/Fashion-MNIST2.png" style="max-width:100%; height:auto;" />
      <br/>
      <strong>Fashion-MNIST</strong>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="images/wine.png" style="max-width:100%; height:auto;" />
      <br/>
      <strong>wine</strong>
    </td>
  </tr>
</table>
