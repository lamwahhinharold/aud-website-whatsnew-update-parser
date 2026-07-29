HOME_ROW_TEMPLATE = """\
<a href="{href}">
  <div class="newsinfo">
    <div class="issuedate">{date_display}</div>
    <div class="content">
      {title}
    </div>
  </div>
</a>
"""

SUMMARY_ROW_TEMPLATE = """\
<tr>
  <td width="20%" class="tableContent" height="11">{date_display}</td>
  <td width="72%" class="tableContent" height="11">
    <a href="{href}">{title}</a>
  </td>
</tr>
"""

ARTICLE_WRAPPER_TEMPLATE = """\
<!doctype html>
<html lang="zh-hk">
<head>
  <meta charset="utf-8">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <meta name="viewport" content="width=device-width, initial-scale=1">

  <title>Audit Commission - What's new</title>
  <meta name="keywords" content="Audit Commission - What's new">
  <meta name="description" content="What's new of Audit Commission - The Government of the Hong Kong Special Administrative Region (HKSAR)">

  <link rel="stylesheet" href="../../css/common.css">
  <link rel="stylesheet" href="../../css/responsive.css">

  <script src="../../js/jquery.min.js"></script>
  <script src="../../js/common.js"></script>
</head>

<body class="page-about" data-nav-current="new" data-sidebar-current="new">
  <div id="header"></div> <!-- header content will be inserted by JavaScript -->

  <!-- Main Body -->
  <div class="layout-with-sidebar">
    <nav aria-label="breadcrumb" class="breadcrumb-container">
      <ol class="breadcrumb">
        <li class="breadcrumb-item"><a href="../home/home.htm">Home</a></li>
        <li class="breadcrumb-item active" aria-current="page"><a href="../new/new_sum.htm">What's new</a></li>
      </ol>
    </nav>

        <div id="second-body">
      <h2 class="main-title">What's new</h2>
      <div id="content">
        <h6 class="page-title"><img src="../../images/title_icon.png">&nbsp;What's new</h6>

            <!-- -->
<style>
 div.u {{
   border-bottom: 1px solid black;
   display: inline;
 }}
</style>

<div class="news-textarea ">

{content}

            </div>

            </div>
        </div>
    </div>

    <div id="footer"></div> <!-- footer content will be inserted by JavaScript -->
</body>
</html>
"""

ARTICLE_TITLE_TEMPLATE = """<h6><p style="text-align: center;" "font-size":+1";><b>{headline}</b></p></h6>"""

TEXT_BLOCK_TEMPLATE = """<p style="text-align: justify;">
{text}
</p>"""

IMG_BLOCK_TEMPLATE = """<p align="center">
<img src="../../images/2new_image/{date}_{img_num}.{ext}">
<br/>
<br/>{caption}
<br/>
</p>"""