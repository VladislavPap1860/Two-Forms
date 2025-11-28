using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Data;
using System.Windows.Documents;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Media.Imaging;
using System.Windows.Shapes;

namespace Two_Forms
{
    /// <summary>
    /// Логика взаимодействия для Second_Window.xaml
    /// </summary>
    public partial class Second_Window : Window
    {
        public Second_Window()
        {
            InitializeComponent();
        }

        private void OpenWindow_Click(object sender, RoutedEventArgs e)
        {
            //MessageBox.Show("Hello wpf!");
            var MainWindow = new MainWindow();
            MainWindow.Show();
            this.Close();

        }
    }
}
