<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet xmlns:xsl="http://www.w3.org/1999/XSL/Transform" version="1.0">

  <xsl:output method="html" indent="yes" encoding="UTF-8"/>

  <xsl:template match="/movie">
    <html>
      <head>
        <title><xsl:value-of select="@title"/> - Plot Summary</title>
        <style>
          body { font-family: Arial, sans-serif; margin: 2em; }
          h1 { color: darkblue; }
          .entity { font-weight: bold; color: darkred; }
          .label { font-size: 0.8em; color: gray; }
        </style>
      </head>
      <body>
        <h1><xsl:value-of select="@title"/> (<xsl:value-of select="@year"/>)</h1>
        <h3>Genre: <xsl:value-of select="@genre"/></h3>
        <hr/>
        <div>
          <xsl:for-each select="plot/*">
            <xsl:choose>
              <xsl:when test="self::entity">
                <span class="entity">
                  <xsl:value-of select="."/>
                  <span class="label">[<xsl:value-of select="@type"/>]</span>
                </span>
              </xsl:when>
              <xsl:otherwise>
                <span><xsl:value-of select="."/></span>
              </xsl:otherwise>
            </xsl:choose>
          </xsl:for-each>
        </div>
      </body>
    </html>
  </xsl:template>

</xsl:stylesheet>
