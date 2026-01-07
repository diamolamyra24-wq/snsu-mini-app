import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router, RouterModule } from '@angular/router';
import { HttpClient, HttpClientModule } from '@angular/common/http';
import {
  IonContent,
  IonHeader,
  IonTitle,
  IonToolbar,
  IonButtons,
  IonMenuButton,
  IonCard,
  IonGrid,
  IonRow,
  IonCol,
  IonIcon,
  IonImg,
  IonBackButton,
  IonButton,
  IonCardHeader,
  IonCardTitle,
  IonCardContent,
} from '@ionic/angular/standalone';
import { addIcons } from 'ionicons';
import {
  school,
  people,
  book,
  peopleCircle,
  person,
  flask,
  library,
  ribbon,
  business,
} from 'ionicons/icons';

// ✅ Add icons for IonIcon usage
addIcons({
  school,
  people,
  book,
  peopleCircle,
  person,
  flask,
  library,
  ribbon,
  business,
});

@Component({
  selector: 'app-home',
  templateUrl: './home.page.html',
  styleUrls: ['./home.page.scss'],
  standalone: true,
  imports: [
    RouterModule,
    HttpClientModule,
    IonCardContent,
    IonCardTitle,
    IonCardHeader,
    IonButton,
    IonImg,
    IonIcon,
    IonCol,
    IonRow,
    IonGrid,
    IonCard,
    IonButtons,
    IonContent,
    IonHeader,
    IonTitle,
    IonToolbar,
    CommonModule,
    FormsModule,
    IonMenuButton,
    IonBackButton,
  ],
})
export class HomePage implements OnInit {
  // ✅ Declare a private WebSocket property for real-time communication
  private socket!: WebSocket;

  // ✅ Inject HttpClient and Router
  constructor(private http: HttpClient, private router: Router) {}

  ngOnInit() {
    // ✅ Establish connection to the WebSocket server
    this.socket = new WebSocket('ws://localhost:8080');

    // ✅ Triggered when WebSocket successfully connects
    this.socket.onopen = () => {
      console.log('🟢 WebSocket connected');
      this.socket.send('Hello from client!');
    };

    // ✅ Triggered when a message is received from the server
    this.socket.onmessage = (event) => {
      console.log('📨 Message from server:', event.data);
    };

    // ✅ Triggered when there's an error in the WebSocket connection
    this.socket.onerror = (error) => {
      console.error('❌ WebSocket error:', error);
    };

    // ✅ Triggered when the WebSocket connection is closed
    this.socket.onclose = () => {
      console.log('🔌 WebSocket disconnected');
    };
  }

  // ✅ Full working logout function
  logout() {
    console.log('Logging out...');

    // Clear localStorage user data
    localStorage.removeItem('user');

    // Call backend to clear PHP session
    this.http.post('http://localhost:8080/snsu-sample/logout.php', {}).subscribe({
      next: (res: any) => {
        console.log('✅ Logout successful', res);
        alert('You have been logged out.');
        this.router.navigate(['/login']); // 👈 Redirect to login page
      },
      error: (err) => {
        console.error('❌ Logout error', err);
        alert('Logout failed. Check your backend connection.');
      },
    });
  }
}