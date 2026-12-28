# frozen_string_literal: true

# Contrato de _includes/meme.html: en el blog se ve la imagen con crédito; en
# dev.to vuelve el texto irónico con enlace y sin imagen.
# `--romper` quita la regla del conversor en memoria: la prueba debe salir 1.
ROMPER = ARGV.delete("--romper")

require "minitest/autorun"
require "jekyll"
require_relative "../scripts/jekyll_to_devto"

if ROMPER
  JekyllToDevto.singleton_class.send(:define_method, :transform_meme_include) do |arguments, _warnings|
    transform_figure_include(arguments, "https://3cucharadas.cl")
  end
end

class MemeIncludeTest < Minitest::Test
  INCLUDE = '{% include meme.html image_path="/assets/images/x/xkcd-882-significant-540x1498.png" ' \
            'ancho="540" alto="1498" ancho_visible="540" alt="Una viñeta" caption="Al 95 % de confianza." ' \
            'obra="Significant" credito="xkcd n.º 882, de Randall Munroe" fuente="https://xkcd.com/882/" ' \
            'licencia="cc-by-nc-2.5" texto="Probé veinte \"colores\" y uno resultó." %}'

  def devto(source)
    JekyllToDevto.transform(source, canonical_url: "https://3cucharadas.cl/x/", page: {}).body
  end

  def test_devto_recupera_el_texto_sin_imagen
    result = devto("Antes.\n\n#{INCLUDE}\n\nDespués.\n")

    assert_includes result, 'Probé veinte "colores" y uno resultó. ([xkcd n.º 882, de Randall Munroe](https://xkcd.com/882/))'
    refute_includes result, "xkcd-882-significant"
    assert_includes result, "Después."
  end

  def render(lang, source = INCLUDE)
    config = Jekyll.configuration("source" => File.expand_path("..", __dir__), "quiet" => true,
                                  "plugins" => [], "plugins_dir" => "/nonexistent", "baseurl" => "")
    site = Jekyll::Site.new(config)
    Liquid::Template.parse(source).render!({ "page" => { "lang" => lang } },
                                          registers: { site: site, page: { "path" => "x.md" } })
  end

  def test_blog_muestra_imagen_credito_y_licencia_por_idioma
    es = render("es")

    assert_includes es, 'src="/assets/images/x/xkcd-882-significant-540x1498.png"'
    assert_includes es, 'alt="Una viñeta"'
    assert_includes es, "Al 95 % de confianza."
    assert_includes es, 'href="https://xkcd.com/882/"'
    assert_includes es, "Licencia <a"
    refute_includes es, "colores"
    assert_includes render("en"), "Licensed under <a"
  end

  def test_blog_no_atribuye_licencia_a_un_clasico
    refute_includes render("es", INCLUDE.sub("cc-by-nc-2.5", "no-aclarada")), "creativecommons"
  end
end
